from pathlib import Path


def replace_once(path: str, old: str, new: str) -> None:
    file = Path(path)
    text = file.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{path}: expected one match, found {count}: {old[:100]!r}")
    file.write_text(text.replace(old, new, 1), encoding="utf-8")


def replace_count(path: str, old: str, new: str, expected: int) -> None:
    file = Path(path)
    text = file.read_text(encoding="utf-8")
    count = text.count(old)
    if count != expected:
        raise RuntimeError(f"{path}: expected {expected} matches, found {count}: {old[:100]!r}")
    file.write_text(text.replace(old, new), encoding="utf-8")


constants = "src/constants.ts"
replace_once(
    constants,
    '  OPENROUTER_GROK_4_3 = "x-ai/grok-4.3",\n  SILICONFLOW_DEEPSEEK_V3 = "deepseek-ai/DeepSeek-V3",',
    '  OPENROUTER_GROK_4_3 = "x-ai/grok-4.3",\n  ROUTERAI_GPT_4O = "openai/gpt-4o",\n  SILICONFLOW_DEEPSEEK_V3 = "deepseek-ai/DeepSeek-V3",',
)
replace_once(
    constants,
    'export enum ChatModelProviders {\n  OPENROUTERAI = "openrouterai",\n  OPENAI = "openai",',
    'export enum ChatModelProviders {\n  OPENROUTERAI = "openrouterai",\n  ROUTERAI = "routerai",\n  OPENAI = "openai",',
)
replace_once(
    constants,
    '  // Disabled models\n  {\n    name: ChatModels.OPENROUTER_GEMINI_3_PRO_PREVIEW,',
    '  // Disabled models\n  {\n    name: ChatModels.ROUTERAI_GPT_4O,\n    provider: ChatModelProviders.ROUTERAI,\n    enabled: false,\n    isBuiltIn: true,\n    projectEnabled: true,\n    capabilities: [ModelCapability.VISION],\n  },\n  {\n    name: ChatModels.OPENROUTER_GEMINI_3_PRO_PREVIEW,',
)
replace_once(
    constants,
    """  [ChatModelProviders.OPENROUTERAI]: {
    label: "OpenRouter",
    host: "https://openrouter.ai/api/v1/",
    curlBaseURL: "https://openrouter.ai/api/v1",
    keyManagementURL: "https://openrouter.ai/keys",
    listModelURL: "https://openrouter.ai/api/v1/models",
    testModel: ChatModels.OPENROUTER_GPT_5_4_MINI,
  },
  [ChatModelProviders.GOOGLE]: {""",
    """  [ChatModelProviders.OPENROUTERAI]: {
    label: "OpenRouter",
    host: "https://openrouter.ai/api/v1/",
    curlBaseURL: "https://openrouter.ai/api/v1",
    keyManagementURL: "https://openrouter.ai/keys",
    listModelURL: "https://openrouter.ai/api/v1/models",
    testModel: ChatModels.OPENROUTER_GPT_5_4_MINI,
  },
  [ChatModelProviders.ROUTERAI]: {
    label: "RouterAI",
    host: "https://routerai.ru/api/v1",
    curlBaseURL: "https://routerai.ru/api/v1",
    keyManagementURL: "https://routerai.ru/settings/keys",
    listModelURL: "",
    testModel: ChatModels.ROUTERAI_GPT_4O,
  },
  [ChatModelProviders.GOOGLE]: {""",
)
replace_once(
    constants,
    '  openrouterai: "openRouterAiApiKey",\n  cohereai: "cohereApiKey",',
    '  openrouterai: "openRouterAiApiKey",\n  routerai: "routerAiApiKey",\n  cohereai: "cohereApiKey",',
)
replace_once(
    constants,
    '  openRouterAiApiKey: "",\n  xaiApiKey: "",',
    '  openRouterAiApiKey: "",\n  routerAiApiKey: "",\n  xaiApiKey: "",',
)

replace_once(
    "src/settings/model.ts",
    '  openRouterAiApiKey: string;\n  xaiApiKey: string;',
    '  openRouterAiApiKey: string;\n  routerAiApiKey: string;\n  xaiApiKey: string;',
)

manager = "src/LLMProviders/chatModelManager.ts"
replace_once(
    manager,
    '  [ChatModelProviders.OPENROUTERAI]: ChatOpenRouter,\n  [ChatModelProviders.OLLAMA]: ChatOllama,',
    '  [ChatModelProviders.OPENROUTERAI]: ChatOpenRouter,\n  [ChatModelProviders.ROUTERAI]: ChatOpenAI,\n  [ChatModelProviders.OLLAMA]: ChatOllama,',
)
replace_once(
    manager,
    '    [ChatModelProviders.OPENROUTERAI]: () => getSettings().openRouterAiApiKey,\n    [ChatModelProviders.GROQ]: () => getSettings().groqApiKey,',
    '    [ChatModelProviders.OPENROUTERAI]: () => getSettings().openRouterAiApiKey,\n    [ChatModelProviders.ROUTERAI]: () => getSettings().routerAiApiKey,\n    [ChatModelProviders.GROQ]: () => getSettings().groqApiKey,',
)
replace_once(
    manager,
    """      [ChatModelProviders.GROQ]: {
        apiKey: await getDecryptedKey(customModel.apiKey || settings.groqApiKey),""",
    """      [ChatModelProviders.ROUTERAI]: {
        modelName: modelName,
        apiKey: await getDecryptedKey(customModel.apiKey || settings.routerAiApiKey),
        streamUsage: customModel.streamUsage ?? false,
        configuration: {
          baseURL: customModel.baseUrl || ProviderInfo[ChatModelProviders.ROUTERAI].host,
          fetch: customModel.enableCors ? safeFetch : undefined,
        },
        ...this.getOpenAISpecialConfig(
          modelName,
          customModel.maxTokens ?? settings.maxTokens,
          customModel.temperature ?? settings.temperature,
          customModel
        ),
      },
      [ChatModelProviders.GROQ]: {
        apiKey: await getDecryptedKey(customModel.apiKey || settings.groqApiKey),""",
)
replace_count(
    manager,
    '          ChatModelProviders.OPENROUTERAI,\n',
    '          ChatModelProviders.OPENROUTERAI,\n          ChatModelProviders.ROUTERAI,\n',
    2,
)

replace_once(
    "src/settings/providerModels.ts",
    '  [ChatModelProviders.OPENROUTERAI]: OpenRouterAIModelResponse;\n  [ChatModelProviders.SILICONFLOW]: SiliconFlowModelResponse;',
    '  [ChatModelProviders.OPENROUTERAI]: OpenRouterAIModelResponse;\n  [ChatModelProviders.ROUTERAI]: OpenAIModelResponse;\n  [ChatModelProviders.SILICONFLOW]: SiliconFlowModelResponse;',
)

replace_once(
    "src/utils/curlCommand.ts",
    '  ChatModelProviders.OPENROUTERAI,\n  ChatModelProviders.GROQ,',
    '  ChatModelProviders.OPENROUTERAI,\n  ChatModelProviders.ROUTERAI,\n  ChatModelProviders.GROQ,',
)

docs = "docs/llm-providers.md"
replace_once(
    docs,
    "Copilot includes 16 built-in AI providers,",
    "Copilot includes 17 built-in AI providers,",
)
replace_once(
    docs,
    """- **Setting key**: `openRouterAiApiKey`

### OpenAI""",
    """- **Setting key**: `openRouterAiApiKey`

### RouterAI

RouterAI is an OpenAI-compatible gateway with billing in rubles and access to models from multiple providers.

- **Get a key**: https://routerai.ru/settings/keys
- **API base URL**: `https://routerai.ru/api/v1`
- **Built-in model**: `openai/gpt-4o` (disabled by default; enable it in Model settings)
- **Other models**: Add them manually in **Settings → Copilot → Model** using the model ID shown by RouterAI
- **Setting key**: `routerAiApiKey`

### OpenAI""",
)
