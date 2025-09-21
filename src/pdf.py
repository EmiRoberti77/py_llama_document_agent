import os
from llama_index.core import StorageContext, VectorStoreIndex, load_index_from_storage, SimpleDirectoryReader
from root import ROOT, DATA
# make sure the .env is read and has a valid OPENAI_API_KEY
from dotenv import load_dotenv
load_dotenv()


def get_index(data, index_name):
    index = None
    if not os.path.exists(index_name):
        print(f"CREATING_INDEX:{index_name}")
        index = VectorStoreIndex.from_documents(data, show_progress=True)
        index.storage_context.persist(persist_dir=index_name)
    else:
        print(f"FOUND_INDEX:{index_name}")
        index = load_index_from_storage(
            StorageContext.from_defaults(persist_dir=index_name)
        )
    
    return index


canada_pdf_path = os.path.join(ROOT, DATA, 'Canada.pdf')
docs = SimpleDirectoryReader(input_files=[canada_pdf_path]).load_data()
canada_index = get_index(docs, "canada")
canada_engine = canada_index.as_query_engine()







