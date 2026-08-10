def create_context(chunks):
    context=""

    for chunk in chunks:
        context+=chunk["text"]+"\n"

    return context