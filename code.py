from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

# carregamento de variáveis de ambiente do .env
load_dotenv()

# declaração do modelo
modelo = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

# declaração do prompt

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Você é um modelo de IA inteligente e amigável."),
        ("user", "{pergunta}"),
    ]
)

# cadeia de processamento (prompt -> modelo -> parser)
cadeia = prompt | modelo | StrOutputParser()


# função python de pergunta com contagem de tokens

total_chars = 0


def perguntar(pergunta: str) -> str:
    global total_chars
    resposta = cadeia.invoke({"pergunta": pergunta})
    total_chars += len(pergunta) + len(resposta)
    print(f"[Total de Tokens: {total_chars // 4}]")
    return resposta


if __name__ == "__main__":
    print("===> Agente de IA com LangChain <===\n")

    perguntas = [
        "Explique engenharia de IA em até 8 palavras.",
        "Por que a engenharia de IA é importante? Explique em até 100 palavras.",
        "Por que Linux é melhor que Windows? Explique em até 40 palavras.",
        "Qual a diferença entre IA e Machine Learning? Explique em até 40 palavras.",
        "Qual a diferença entre IA e Deep Learning? Explique em até 40 palavras.",
    ]

    for p in perguntas:
        print(f"P: {p}")
        print(f"R: {perguntar(p)}\n")
