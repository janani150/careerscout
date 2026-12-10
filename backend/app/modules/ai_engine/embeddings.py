from app.modules.ai_engine.model_loader import model

def generate_embedding(text):

    embedding = model.encode(text)

    return embedding
