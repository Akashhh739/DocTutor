import spacy
from typing import List

# Load spaCy English model for NLP tasks
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model en_core_web_sm...")
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def clean_and_segment_text(raw_text: str) -> List[str]:
    """
    Cleans text and segments into sentences.
    Filters out very short fragments.
    """
    # Increase max length to avoid errors on large documents
    nlp.max_length = len(raw_text) + 100000 
    
    doc = nlp(raw_text)
    # Filter sentences to ensure they have meaningful content
    sentences = [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 10]
    return sentences

def chunk_text(sentences: List[str], chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Groups sentences into chunks of approximate word length.
    Preserves sentence boundaries while enforcing chunk size and overlap.
    
    Args:
        sentences (List[str]): List of segmented sentences.
        chunk_size (int): Target chunk size in words.
        overlap (int): Number of words to overlap between chunks.
        
    Returns:
        List[str]: Document text separated into discrete chunks.
    """
    chunks = []
    current_chunk_sentences = []
    current_length = 0
    
    for sentence in sentences:
        words = sentence.split()
        word_count = len(words)
        
        # If adding this sentence exceeds chunk size, finalize current chunk
        if current_length + word_count > chunk_size and current_chunk_sentences:
            chunks.append(" ".join(current_chunk_sentences))
            
            # Start new chunk with overlap
            overlap_words = 0
            overlap_sentences = []
            
            # Walk backwards to find sentences that fit within the overlap limit
            for s in reversed(current_chunk_sentences):
                overlap_words += len(s.split())
                overlap_sentences.insert(0, s)
                if overlap_words >= overlap:
                    break
            
            current_chunk_sentences = overlap_sentences
            current_length = sum(len(s.split()) for s in overlap_sentences)
        
        current_chunk_sentences.append(sentence)
        current_length += word_count
        
    # Add final chunk if not empty
    if current_chunk_sentences:
        chunks.append(" ".join(current_chunk_sentences))
        
    return chunks
