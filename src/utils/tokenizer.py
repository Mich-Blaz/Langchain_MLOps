import tiktoken
import requests
import os 
from dotenv import load_dotenv
load_dotenv()

ENCODING = tiktoken.get_encoding("cl100k_base")

def count_tokens(text: str) -> int:
    return len(ENCODING.encode(text))

def truncate_to_tokens(text: str, max_tokens: int) -> str:
    """Return the beginning of the text, limited to max_tokens tokens."""
    return ENCODING.decode(ENCODING.encode(text)[:max_tokens])


def count_token_provider(text:str)-> int:
    endpoint = '/vllm-tokenize'
    headers = {'Authorization':f"Bearer {os.getenv('LITELLM_SECRET_KEY')}",
                'Content-Type': 'application/json'}
    core = {"model" : os.getenv('TOKENIZER_MODEL'),
            "prompt": text}
    r = requests.post(os.getenv('LITELLM_URL')+endpoint,headers = headers, json = core)
    try:
        jf = r.json().get('count')
        return jf
    except Exception as e:
        print('An Error Occured : ',e)
        return None

if __name__ == "__main__":
    text = """
    Authorization headers set with headers= will be overridden if credentials are specified in .netrc, which in turn will be overridden by the auth= parameter. Requests will search for the netrc file at ~/.netrc, ~/_netrc, or at the path specified by the NETRC environment variable. Check details in netrc authentication.

    Authorization headers will be removed if you get redirected off-host.

    Proxy-Authorization headers will be overridden by proxy credentials provided in the URL.

    """
    nb = count_tokens(text)
    print("=========================\n",nb)
    nbp = count_token_provider(text)
    print("=========================\n",nbp)