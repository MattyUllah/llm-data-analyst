
import sqlite3
import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama


def get_query(myquery):
    prompt=  ChatPromptTemplate.from_template("""
                    You are an expert in converting English questions to SQL query!
                    The SQL database has the name STUDENT and has the following columns - NAME, COURSE, 
                    SECTION and MARKS. For example, 
                    Example 1 - How many entries of records are present?, 
                        the SQL command will be something like this SELECT COUNT(*) FROM STUDENT;
                    Example 2 - Tell me all the students studying in Data Science COURSE?, 
                        the SQL command will be something like this SELECT * FROM STUDENT 
                        where COURSE="Data Science"; 
                    also the sql code should not have ``` in beginning or end and sql word in output.
                    Now convert the following question in English to a valid SQL Query: {myquery}. 
                    No preamble, only valid SQL please
                                                       """)
    llm = ChatOllama(model="llama3")
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"myquery": myquery})
    return response

def data_from_db(sqlquery):
      database = "student.db"
      with sqlite3.connect(database) as conn:
        return conn.execute(sqlquery).fetchall()

    
def main():
    st.header("LLM-DATA-ANALYST(TEXT-To-SQL)")
    myquery=st.text_input("input")
    submit=st.button("submit")
    if submit:
        sqlquery =get_query(myquery)
        getdata = data_from_db(sqlquery)
       
        
        
        for row in getdata:
            st.header(row)
        
if __name__ == "__main__":
    main()
