from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    )

text = ["my name is flish ferb"
        "it my final year"
        "i am searcing job"
        ]

vector = embedding.embed_documents(text)

print(vector)