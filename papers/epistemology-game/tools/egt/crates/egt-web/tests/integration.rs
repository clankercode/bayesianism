//! Integration tests for egt-web server.
//!
//! Uses a temporary run directory to test HTTP endpoints and WebSocket protocol.

use std::fs;
use std::path::PathBuf;
use std::time::SystemTime;

use serde_json::Value;

fn create_test_run() -> PathBuf {
    let nanos = SystemTime::now()
        .duration_since(SystemTime::UNIX_EPOCH)
        .unwrap()
        .as_nanos();
    let dir = std::env::temp_dir().join(format!("egt-web-test-{}", nanos));
    fs::create_dir_all(&dir).unwrap();
    fs::create_dir_all(dir.join("logs")).unwrap();

    fs::write(
        dir.join("RUN-CONFIG.env"),
        "SHORTCODE=test-001\nSCHOOL=bayesianism\nFIRST_ROLE=defender\nDEFENDER_NAME=Alice\nCHALLENGER_NAME=Bob\n",
    )
    .unwrap();

    let turn1 = "---\nturn: 1\nrole: defender\ntype: opening\nactive_line: root\ncontrol: agents\nnext_role: challenger\nreferee_requested: false\ndispute_status: none\nresult_status: running\n---\n\nThis is turn 1 body.\n";
    fs::write(dir.join("001-epistgame-bayesianism.md"), turn1).unwrap();

    let turn2 = "---\nturn: 2\nrole: challenger\ntype: challenge\nactive_line: root\ncontrol: agents\nnext_role: defender\nreferee_requested: false\ndispute_status: none\nresult_status: running\n---\n\nThis is turn 2 body.\n";
    fs::write(dir.join("002-epistgame-bayesianism.md"), turn2).unwrap();

    fs::write(
        dir.join("RESULT.json"),
        r#"{"shortcode":"test-001","school":"bayesianism","status":"running"}"#,
    )
    .unwrap();

    dir
}

/// Single comprehensive test covering HTTP endpoints + WS snapshot + live detection.
///
/// Runs as one test to avoid spawning multiple non-cancellable watcher threads.
#[tokio::test(flavor = "multi_thread", worker_threads = 2)]
async fn test_server_full() {
    let run_dir = create_test_run();
    let (_state, port) = egt_web::start_server(&run_dir, 0, "test-001", "bayesianism")
        .await
        .unwrap();

    // ── HTTP endpoints ──

    // /health
    let resp = reqwest::get(format!("http://127.0.0.1:{}/health", port))
        .await
        .unwrap();
    assert_eq!(resp.status(), 200);
    assert_eq!(resp.text().await.unwrap(), "ok");

    // / (index)
    let resp = reqwest::get(format!("http://127.0.0.1:{}/", port))
        .await
        .unwrap();
    assert_eq!(resp.status(), 200);
    let body = resp.text().await.unwrap();
    assert!(body.contains("egt monitor"), "index should contain 'egt monitor'");

    // /static/style.css
    let resp = reqwest::get(format!("http://127.0.0.1:{}/static/style.css", port))
        .await
        .unwrap();
    assert_eq!(resp.status(), 200);
    let ct = resp.headers().get("content-type").unwrap().to_str().unwrap();
    assert!(ct.contains("text/css"));

    // /static/app.js
    let resp = reqwest::get(format!("http://127.0.0.1:{}/static/app.js", port))
        .await
        .unwrap();
    assert_eq!(resp.status(), 200);
    let ct = resp.headers().get("content-type").unwrap().to_str().unwrap();
    assert!(ct.contains("javascript"));

    // ── WebSocket snapshot ──

    let (mut ws, _) =
        tokio_tungstenite::connect_async(format!("ws://127.0.0.1:{}/ws/v1", port))
            .await
            .expect("WS connect failed");

    use futures_util::StreamExt;

    // hello
    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "hello");
    assert_eq!(v["protocol_version"], "1");
    assert_eq!(v["shortcode"], "test-001");
    assert_eq!(v["school"], "bayesianism");

    // run.config
    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "run.config");
    assert_eq!(v["config"]["SCHOOL"], "bayesianism");

    // run.result
    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "run.result");
    assert_eq!(v["result"]["status"], "running");

    // run.status
    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "run.status");

    // turn.full x2
    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "turn.full");
    assert_eq!(v["seq"], 1);
    assert_eq!(v["role"], "defender");
    assert!(v["body"].as_str().unwrap().contains("turn 1 body"));

    let msg = ws.next().await.unwrap().unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "turn.full");
    assert_eq!(v["seq"], 2);
    assert_eq!(v["role"], "challenger");

    // ── Live turn detection ──

    let turn3 = "---\nturn: 3\nrole: defender\ntype: reply\nactive_line: root\ncontrol: agents\nnext_role: challenger\nreferee_requested: false\ndispute_status: none\nresult_status: running\n---\n\nTurn 3 live!\n";
    fs::write(run_dir.join("003-epistgame-bayesianism.md"), turn3).unwrap();

    let msg = tokio::time::timeout(std::time::Duration::from_secs(5), ws.next())
        .await
        .expect("timeout waiting for live turn")
        .unwrap()
        .unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "turn.full");
    assert_eq!(v["seq"], 3);
    assert!(v["body"].as_str().unwrap().contains("Turn 3 live"));

    // ── Live RESULT.json change ──

    fs::write(
        run_dir.join("RESULT.json"),
        r#"{"shortcode":"test-001","school":"bayesianism","status":"ended","winner_role":"challenger"}"#,
    )
    .unwrap();

    let msg = tokio::time::timeout(std::time::Duration::from_secs(5), ws.next())
        .await
        .expect("timeout waiting for result update")
        .unwrap()
        .unwrap();
    let v: Value = serde_json::from_str(msg.to_text().unwrap()).unwrap();
    assert_eq!(v["type"], "run.result");
    assert_eq!(v["result"]["status"], "ended");

    // Clean up
    fs::remove_dir_all(&run_dir).ok();
}
