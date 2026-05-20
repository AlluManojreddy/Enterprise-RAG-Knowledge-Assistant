# Import NumPy
import numpy as np

# Create random embeddings
# 10 rows and 1536 dimensions
sample_embeddings = np.random.rand(10, 1536)

# Save embeddings
np.save(
    "data/processed/embeddings.npy",
    sample_embeddings
)

print("Embeddings file created")