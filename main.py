from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()
def main():
    model = os.getenv("MODEL")
    api_key = os.getenv("OPENROUTER_API_KEY")
    print(model, api_key)
    model = ChatOpenRouter(model=model, api_key=api_key)
    st.title("My First App")
    name = st.text_input("Enter your question")
    st.write(f"Hello, {name}!")

    response = model.invoke(f"what is the captial of  {name}?")

    print(response)

if __name__ == "__main__":
    main()
