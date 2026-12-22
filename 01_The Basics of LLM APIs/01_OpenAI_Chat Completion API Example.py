import os # 파이썬의 기본으로 들어있는 os 모듈 : 운영체계와 관련된 기능을 모아둔 도구상자 여기서는 환경변수를 읽을 때 사용함.
from dotenv import load_dotenv # .env 파일을 읽어서 환경변수로 등록해준다.
from httpx import Client
from openai import OpenAI, responses # 외부패키지에 OpenAI라는 클래스 가져오기 : 클래스로 만든 객체가 OpenAI 서버와 대화하는 창구가 된다.

# .env 파일에서 환경변수 로드
load_dotenv(".env") # load_dotenv()를 쓰면 자동적으로 폴더안에서의 .env를 찾는데 명시해서 작성하겠음.

# openAPI key 가져오기
api_key = os.environ.get("OpenAI_API_Key")

Client = OpenAI(api_key=api_key)

def get_chat_completion(prompt, model="gpt-6-luna"):
    # 챗 컴플리션 API를 사용하여 AI의 응답을 받는 함수
    # chat : 대화 형식으로 입력을 주고받음
    # Completion : 대화를 이어서 완성해준다는 뜻, 주어진 대화 다음에 올 답변을 AI가 채워 넣음

    responses = Client.chat.completions.create(
        model=model,
        messages=[ # 첫번째는 AI에게 너는 이런 역할이야 라고 성격과 규칙을 알려주는 지시문
                   # 두번째는 사용자가 입력한 질문을 전달하는 부분
                   # API는 대화를 글자 덩어리로 받지 않고 "누가 한 말인지"를 구분해서 받는다. 같은 문장이라도 말한 사람에 따라 AI가 다르게 취급하기 때문이다.
                   # system = develper, user = user, assistant=AI(이전에 AI가 한 답변(대화기록용))
            {"role": "system","content": "당신은 친절하고 도움이 되는 AI 비서입니다."}, # System은 개발자를 뜻함
            {"role": "user", "content":prompt}
        ]
    )

    # 응답 텍스트 반환
    return responses.choices[0].message.content

if __name__ == "__main__":
    # 파이썬은 파일을 실행할 때 __name__이라는 변수에 값을 자동으로 넣어준다.

    # 사용자 입력받기
    user_prompt = input("AI에게 물어볼 질문을 입력하세요 : ")
    # AI 응답받기
    response = get_chat_completion(user_prompt)
    print("\nAI 응답:")
    print(response)

