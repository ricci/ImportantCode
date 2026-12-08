def visualize_reactivity(tensor):
    import numpy as np
    
    if len(tensor.shape) != 3:
        raise ValueError("Input tensor must be a 3D array")

    # Compute feature dimensions and activation values for each dimension (channel, time, spatial axes)
    features = [np.arange(1), float(np.sqrt(len(tensor)))] * tensor.dim_()
    
    if len(features[0]) != 4:
        raise ValueError("Feature set must have exactly 4 elements")

    # Create a dense output representation (embedding of hidden state + context)
    embedding = np.zeros_like(tensor)
    for i in range(len(tensor.shape)):
        idx = tensor[i] % len(features[0])
        if not hasattr(embedding, 'shape'):
            embedding = float(np.eye(1)) * features[idx][i].item()
        
        # Add a small noise component (Laplacian regularization) to make it look like real neural activity
        L = np.diag([tensor.shape[0]])  # Laplacian matrix for regularization
        if not hasattr(embedding, 'shape'):
            embedding += float(L * tensor[i] % len(features[1]))
        
        embed_data = features[idx][i].item() + embedding
    
    return {
        "encoding": embedding.tolist(),
        "context_features": features[:-2],  # Exclude the last one (final activation) to save space and avoid self-assignment in context graph
        "output_type": np.float32,
        "dimensionality": len(embedding),
        "type_name": 'reactivity_map'
    }

# Example usage: obj['output'] = visualize_reactivity(obj['input_tensor'])
