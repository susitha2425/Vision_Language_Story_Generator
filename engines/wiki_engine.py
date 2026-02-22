import wikipedia

def fetch_wikipedia_info(query):
    try:
        summary = wikipedia.summary(query, sentences=3)
        return summary
    except:
        return "No Wikipedia information found."