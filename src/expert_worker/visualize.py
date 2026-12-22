import numpy as np
import plotly.graph_objects as go
from sklearn.manifold import TSNE
from pathlib import Path
from langchain_chroma import Chroma

BASE_DIR = Path(__file__).resolve().parent
DB_NAME = str(BASE_DIR.parent.parent / "vectordb")

vectorstore = Chroma(persist_directory=DB_NAME)

# Retrieve embeddings, documents and metadata
result = vectorstore.get(
    include=["embeddings", "documents", "metadatas"]
)

vectors = np.array(result["embeddings"])
documents = result["documents"]
metadatas = result["metadatas"]

doc_types = [
    metadata.get("doc_type", "unknown")
    for metadata in metadatas
]

# Define colours for cybersecurity document categories
color_map = {
    "linux": "blue",
    "reconnaissance": "green",
    "enumeration": "red",
    "network_scanning": "orange",
    "network_security": "purple",
    "cryptography_fundamentals": "cyan",
    "classical_ciphers": "pink",
    "applied_cryptography": "yellow",
    "software_security": "lime",
    "secure_communication": "brown"
}

colors = [
    color_map.get(t, "gray") for t in doc_types
]

# Check the number of vectors
print(f"Number of vectors: {len(vectors)}")
print(f"Embedding shape: {vectors.shape}")

if len(vectors) < 4:
    raise ValueError("Not enough vectors for 2D and 3D visualisation.")

perplexity = min(10, len(vectors) - 1)

# Prepare hover text
hover_text = [
    f"Type: {t}<br>Text: {d[:100]}..."
    for t, d in zip(doc_types, documents)
]


# -----------------------------------------
# 2D VISUALISATION
# -----------------------------------------

tsne = TSNE(
    n_components=2,
    random_state=42,
    perplexity=perplexity
)

reduced_vectors = tsne.fit_transform(vectors)

fig = go.Figure(data=[go.Scatter(
    x=reduced_vectors[:, 0],
    y=reduced_vectors[:, 1],
    mode="markers",
    marker=dict(
        size=7,
        color=colors,
        opacity=0.8
    ),
    text=hover_text,
    hoverinfo="text"
)])

fig.update_layout(
    title="CyberSec RAG - 2D Vector Store Visualization",
    xaxis_title="t-SNE Dimension 1",
    yaxis_title="t-SNE Dimension 2",
    template="plotly_dark",
    width=800,
    height=600,
    margin=dict(r=20, b=10, l=10, t=40)
)

fig.show()


# -----------------------------------------
# 3D VISUALISATION
# -----------------------------------------

tsne = TSNE(
    n_components=3,
    random_state=42,
    perplexity=perplexity
)

reduced_vectors = tsne.fit_transform(vectors)

fig = go.Figure(data=[go.Scatter3d(
    x=reduced_vectors[:, 0],
    y=reduced_vectors[:, 1],
    z=reduced_vectors[:, 2],
    mode="markers",
    marker=dict(
        size=5,
        color=colors,
        opacity=0.8
    ),
    text=hover_text,
    hoverinfo="text"
)])

fig.update_layout(
    title="CyberSec RAG - 3D Vector Store Visualization",
    scene=dict(
        xaxis_title="t-SNE Dimension 1",
        yaxis_title="t-SNE Dimension 2",
        zaxis_title="t-SNE Dimension 3"
    ),
    template="plotly_dark",
    width=900,
    height=700,
    margin=dict(r=10, b=10, l=10, t=40)
)

fig.show()