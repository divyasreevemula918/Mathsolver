# import streamlit as st
# from langchain_groq import ChatGroq
# from langchain_core.prompts import PromptTemplate
# from langchain_community.utilities import WikipediaAPIWrapper
# # from langchain.agents.agent_types import AgentType
# # from langchain.agents import Tool, initialize_agent
# from langchain.agents import create_react_agent
# from langchain.callbacks import StreamlitCallbackHandler
# from langchain_classic.chains import LLMMathChain,LLMChain
# st.set_page_config(page_title="Text to Math problm solver and Datasearch assistant")
# st.title("Text to Math problem solver using google gemma 2")
# groq_api_key=st.sidebar.text_input(label="Groq API Key",type="password")
# if not groq_api_key:
#     st.info("please add your groq API Key to continue")
#     st.stop()
# llm=ChatGroq(model="Gemma2-9b-It",groq_api_key=groq_api_key)
# wikipedia_wrapper=WikipediaAPIWrapper()
# wikipedia_tool=Tool(
#     name="wikipedia",
#     func=wikipedia_wrapper.run,
#     description="A tool for searching the internet and solving your math problem"
# )
# math_chain=LLMMathChain.from_llm(llm=llm)
# calculator=Tool(
#     name="calculator",
#     func=math_chain.run,
#     description="A tools for answering math related questions, only input mathematical expression need to be provided"
# )
# prompt="""your a agent tasked for solving users mathematical question. logically arrive at the solution and provide a detailed solution and display it point wisefor the question below
# Question:{question}
# Answer:
# """
# prompt_template=PromptTemplate(
#     input_variables=["question"],
#     template=prompt
# )
# chain=LLMChain(llm=llm,prompt=prompt_template)
# reasoning_tool=Tool(
#     name="Reasoning tool",
#     func=chain.run,
#     description="A tool for answering logicbased and reasoning questions"
# )

# assistant_agent=initialize_agent(
#     tools=[wikipedia_tool,calculator,reasoning_tool],
#     llm=llm,
#     agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
#     verbose=False,
#     handle_parsing_errors=True
# )
# if "messages" not in st.session_state:
#     st.session_state["messages"]=[
#         {"role":"assistant","content":"Hi, I am a Math chatbot who can answer all your math questions"}
#     ]
# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg["content"])
# def generate_response(user_question):
#     response=assistant_agent.invoke({"input":question})
# question=st.text_area("area of rectangle")
# if st.button("find my answer"):
#     if question:
#         with st.spinner("Generate Response.."):
#             st.session_state.messages.append({"role":"user","content":question})
#             st.chat_message("user").write(question)
#             st_cb=StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)
#             response=assistant_agent.run(st.session_state.messages,callbacks=[st_cb])
#             st.session_state.messages.append({"role":"assistant","content":response})
#             st.write("### Response:")
#             st.success(response)
#     else:
#         st.warning("please enter the question")
# import streamlit as st
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.tools import Tool

# from langchain_community.utilities import WikipediaAPIWrapper
# from langchain.chains import LLMMathChain

# from langchain.agents import AgentExecutor, create_react_agent
# from langchain.callbacks import StreamlitCallbackHandler
# from langchain_core.prompts import MessagesPlaceholder

# # ---------------- UI ----------------
# st.set_page_config(page_title="Math Solver + Search Assistant")
# st.title("🧮 Text to Math Problem Solver (Groq + LangChain)")


# # ---------------- API KEY ----------------
# groq_api_key = st.sidebar.text_input("Groq API Key", type="password")

# if not groq_api_key:
#     st.info("Please add your Groq API Key to continue")
#     st.stop()


# # ---------------- LLM ----------------
# llm = ChatGroq(
#     model="gemma2-9b-it",
#     groq_api_key=groq_api_key
# )


# # ---------------- TOOLS ----------------

# # Wikipedia tool
# wiki = WikipediaAPIWrapper()

# wikipedia_tool = Tool(
#     name="Wikipedia",
#     func=wiki.run,
#     description="Useful for general knowledge questions"
# )


# # Math tool
# math_chain = LLMMathChain.from_llm(llm)

# calculator_tool = Tool(
#     name="Calculator",
#     func=math_chain.run,
#     description="Useful for solving mathematical expressions"
# )


# # Reasoning tool
# def simple_reasoning(question: str) -> str:
#     return llm.invoke(f"Solve step by step:\n{question}").content

# reasoning_tool = Tool(
#     name="ReasoningTool",
#     func=simple_reasoning,
#     description="Useful for logical reasoning questions"
# )


# tools = [wikipedia_tool, calculator_tool, reasoning_tool]


# # ---------------- PROMPT (IMPORTANT FIX) ----------------
# prompt = ChatPromptTemplate.from_messages([
#     ("system",
#      "You are a helpful assistant. You can use tools when needed.\n\n"
#      "TOOLS:\n{tools}\n\n"
#      "TOOL NAMES:\n{tool_names}"),

#     ("human", "{input}"),

#     MessagesPlaceholder(variable_name="agent_scratchpad")
# ])


# # ---------------- AGENT ----------------
# agent = create_react_agent(
#     llm,
#     tools,
#     prompt
# )

# agent_executor = AgentExecutor(
#     agent=agent,
#     tools=tools,
#     verbose=True,
#     handle_parsing_errors=True
# )


# # ---------------- SESSION STATE ----------------
# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         {"role": "assistant", "content": "Hi! I can solve math problems and answer questions."}
#     ]


# # Show chat history
# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg["content"])


# # ---------------- INPUT ----------------
# question = st.text_input("Enter your question")

# if st.button("Find Answer"):
#     if question:

#         st.session_state.messages.append({"role": "user", "content": question})
#         st.chat_message("user").write(question)

#         st_cb = StreamlitCallbackHandler(st.container())

#         with st.spinner("Thinking..."):
#             response = agent_executor.invoke(
#                 {"input": question},
#                 {"callbacks": [st_cb]}
#             )

#         answer = response["output"]

#         st.session_state.messages.append(
#             {"role": "assistant", "content": answer}
#         )
#         st.chat_message("assistant").write(answer)

#     else:
#         st.warning("Please enter a question")
import streamlit as st

from langchain_groq import ChatGroq
from langchain_core.tools import Tool

from langchain_community.utilities import WikipediaAPIWrapper
from langchain.chains import LLMMathChain

from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub
from langchain.callbacks import StreamlitCallbackHandler


# ---------------- UI ----------------
st.set_page_config(page_title="Math Solver + Search Assistant")
st.title("🧮 Text to Math Problem Solver (Groq + LangChain)")


# ---------------- API KEY ----------------
groq_api_key = st.sidebar.text_input("Groq API Key", type="password")

if not groq_api_key:
    st.info("Please add your Groq API Key to continue")
    st.stop()


# ---------------- LLM ----------------
llm = ChatGroq(
    model="qwen/qwen3.6-27b",
    groq_api_key=groq_api_key
)


# ---------------- TOOLS ----------------

# Wikipedia tool
wiki = WikipediaAPIWrapper()

wikipedia_tool = Tool(
    name="Wikipedia",
    func=wiki.run,
    description="Useful for general knowledge questions"
)


# Math tool
math_chain = LLMMathChain.from_llm(llm)

calculator_tool = Tool(
    name="Calculator",
    func=math_chain.run,
    description="Useful for solving mathematical expressions"
)


# Reasoning tool
def simple_reasoning(question: str) -> str:
    return llm.invoke(f"Solve step by step:\n{question}").content


reasoning_tool = Tool(
    name="ReasoningTool",
    func=simple_reasoning,
    description="Useful for logical reasoning questions"
)


tools = [wikipedia_tool, calculator_tool, reasoning_tool]


# ---------------- PROMPT (IMPORTANT FIX) ----------------
prompt = hub.pull("hwchase17/react")


# ---------------- AGENT ----------------
agent = create_react_agent(
    llm,
    tools,
    prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)


# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I can solve math problems and answer questions."}
    ]


# Show chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])


# ---------------- INPUT ----------------
question = st.text_input("Enter your question")

if st.button("Find Answer"):
    if question:

        st.session_state.messages.append({"role": "user", "content": question})
        st.chat_message("user").write(question)

        st_cb = StreamlitCallbackHandler(st.container())

        with st.spinner("Thinking..."):
            try:
                response = agent_executor.invoke(
                    {"input": question},
                    {"callbacks": [st_cb]}
                )

                answer = response["output"]

            except Exception:
                answer = "Sorry, I couldn't process your request."

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        st.chat_message("assistant").write(answer)

    else:
        st.warning("Please enter a question")