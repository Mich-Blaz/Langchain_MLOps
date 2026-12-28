from src.core.chains import classification_chain, summary_chain, translation_chain

text = """
Artificial intelligence helps machines solve problems, analyze data,
and support humans in tasks such as diagnosis, recommendation, and automation.
"""

# Classification
print("\n--- Classification ---")
classification = classification_chain.invoke({"input": text})
print("Category:", classification.category)
print("Confidence:", classification.confidence)




# Summary
print("\n--- Summary ---")
Summary = summary_chain.invoke({"input": text})
print("summary:", Summary.summary)


Text_to_translate = """I am really good at langchain use and i am sure i'll apply it to next projects easily !! 
"""
# Classification
print("\n--- Translater ---")
translater = translation_chain.invoke({"input": Text_to_translate})
print("translated_text:", translater.translated_text)