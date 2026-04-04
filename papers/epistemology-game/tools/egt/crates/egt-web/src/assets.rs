//! Static asset serving — embedded (release) or filesystem (dev).

use axum::http::{header, StatusCode};
use axum::response::{IntoResponse, Response};

/// Serve static files. In embed-assets mode, files are included at compile time.
/// In dev mode, files are read from the filesystem.
pub async fn serve_asset(
    axum::extract::Path(path): axum::extract::Path<String>,
) -> Response {
    serve_file(&path)
}

/// Serve the index page.
pub async fn serve_index() -> Response {
    serve_file("index.html")
}

fn serve_file(path: &str) -> Response {
    let content = get_file_content(path);
    match content {
        Some(bytes) => {
            let mime = mime_for_path(path);
            (StatusCode::OK, [(header::CONTENT_TYPE, mime)], bytes).into_response()
        }
        None => (StatusCode::NOT_FOUND, "Not found").into_response(),
    }
}

fn mime_for_path(path: &str) -> &'static str {
    if path.ends_with(".html") {
        "text/html; charset=utf-8"
    } else if path.ends_with(".css") {
        "text/css; charset=utf-8"
    } else if path.ends_with(".js") {
        "application/javascript; charset=utf-8"
    } else if path.ends_with(".json") {
        "application/json"
    } else if path.ends_with(".svg") {
        "image/svg+xml"
    } else {
        "application/octet-stream"
    }
}

#[cfg(feature = "embed-assets")]
fn get_file_content(path: &str) -> Option<Vec<u8>> {
    match path {
        "index.html" => Some(include_bytes!("../static/index.html").to_vec()),
        "style.css" => Some(include_bytes!("../static/style.css").to_vec()),
        "app.js" => Some(include_bytes!("../static/app.js").to_vec()),
        _ => None,
    }
}

#[cfg(not(feature = "embed-assets"))]
fn get_file_content(path: &str) -> Option<Vec<u8>> {
    // In dev mode, read from the static/ directory relative to the crate
    let static_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("static");
    let file_path = static_dir.join(path);
    // Prevent path traversal
    if !file_path.starts_with(&static_dir) {
        return None;
    }
    std::fs::read(&file_path).ok()
}
