import tiktoken

from config import MAX_CONTEXT_TOKENS

encoding = tiktoken.get_encoding(
    "cl100k_base"
)

def count_tokens(text):
    return len(
        encoding.encode(text)
    )

def truncate_messages(messages):
    total_tokens = 0
    trimmed_messages = []

    for message in reversed(messages):
        tokens = count_tokens(message["content"]
        )
        if total_tokens + tokens > MAX_CONTEXT_TOKENS:
            break
        trimmed_messages.insert(
            0,
            message
        )

        total_tokens += tokens

    return trimmed_messages