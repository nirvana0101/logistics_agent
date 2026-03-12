import google.generativeai as genai

# 配置 API Key
genai.configure(api_key="AIzaSyBpMSrlrrS_-qxzxePdI6HHaMgWKIG12Pc")

# 列出所有可用模型
print("Available models:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)
