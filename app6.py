import google.generativeai as genai
genai.configure(api_key="AIzaSyB0Onp09FV4Wr4PyFYoX2nBPXLpq6kb2So")

for m in genai.list_models():
    print(m.name)