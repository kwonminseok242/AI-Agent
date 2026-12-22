import os
from openai import OpenAI
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")          # .env를 읽어서 환경변수로 등록 (OpenAI()보다 먼저!)
api_key = os.environ.get("OpenAI_API_Key")

client = OpenAI(api_key=api_key)

def get_responses(prompt, model="gpt-6-luna"):
    # ① 입력된 프롬프트에 대한 AI 응답을 받아오는 함수
    # prompt: 사용자 입력 텍스트
    # model: 사용할 AI 모델 (기본값:gpt-6-luna)
    response = client.responses.create(
        model=model,  # 사용할 모델 지정
        tools=[{"type": "web_search_preview"}],  # ② 웹 검색 도구 활성화
        input=prompt,  # 사용자 입력 전달
    )

    return response.output_text  # 텍스트 응답만 반환


# ③ 스크립트가 직접 실행될 때 실행
if __name__ == "__main__":
    prompt = """
https://platform.openai.com/docs/api-reference/responses/create 
를 읽어서 Responses API에 대해 요약 정리해주세요. 
"""
    output = get_responses(prompt)
    print(output)  # 결과 출력
