use egt_harness::models::resolve_model;
use egt_harness::provider::ProviderPreset;

#[test]
fn kimi_coding_uses_dedicated_key_and_anthropic_protocol() {
    assert_eq!(
        ProviderPreset::KimiCoding.api_key_env(),
        "KIMI_CODING_API_KEY"
    );
    assert_eq!(
        ProviderPreset::KimiCoding.base_url(),
        Some("https://api.kimi.com/coding/")
    );
    assert_eq!(
        ProviderPreset::KimiCoding.wire_protocol(),
        egt_harness::provider::WireProtocol::Anthropic
    );
}

#[test]
fn kimi_and_moonshot_models_remain_separate() {
    let (provider, model) = resolve_model("kimi").expect("kimi shorthand");
    assert_eq!(provider, "kimi-coding");
    assert_eq!(model, "kimi-for-coding");

    let (provider, model) = resolve_model("moonshot").expect("moonshot shorthand");
    assert_eq!(provider, "moonshot");
    assert_eq!(model, "kimi-k2.5");
}

#[test]
fn moonshot_and_groq_shorthands_match_current_provider_contract() {
    assert_eq!(ProviderPreset::Moonshot.api_key_env(), "MOONSHOT_API_KEY");
    assert_eq!(
        ProviderPreset::Moonshot.base_url(),
        Some("https://api.moonshot.ai/v1")
    );
    assert_eq!(
        ProviderPreset::Moonshot.wire_protocol(),
        egt_harness::provider::WireProtocol::OpenAI
    );

    let (provider, model) = resolve_model("groq120").expect("groq shorthand");
    assert_eq!(provider, "groq");
    assert_eq!(model, "openai/gpt-oss-120b");
}
