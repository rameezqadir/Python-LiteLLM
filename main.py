import os
from litellm import completion
from dotenv import load_dotenv

load_dotenv()

def main ():
    api_key = os.getenv("GEMINI_API_KEY")

    response = completion(
        model="gemini/gemini-2.5-flash",
        messages =[
            {
                "role":"user",
                "content": "Please check https://www.sbp.org.pk/careers/ if any lateral hirings is available?"
            }
        ],
    )

    print(response ['choices'][0]['message']['content'])

if __name__=="__main__":
    main()