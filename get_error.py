import sys
import traceback

try:
    import langchain
    import langchain_groq
except Exception as e:
    with open("import_error_log.txt", "w") as f:
        traceback.print_exc(file=f)
