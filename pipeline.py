from langdetect import detect
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
# Assuming your new translate() function is defined above along with summarizer

# For English summarization
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# For non-English summarization (using mT5 or similar)
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

def multilingual_summarizer(text, language):
    model_name = "csebuetnlp/mT5_multilingual_XLSum"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    
    input_ids = tokenizer("summarize: " + text, return_tensors="pt", truncation=True).input_ids
    output_ids = model.generate(input_ids, max_length=150)
    summary = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return summary


# 🔁 Main pipeline function
def run_pipeline(text, target_lang="en"):
    source_lang = detect(text)
    
    # Step 1: Summarization
    if source_lang == "en":
        summary = summarizer(text)[0]['summary_text']
    else:
        summary = multilingual_summarizer(text, source_lang)
    
    # Step 2: Translation
    if source_lang != target_lang:
        translated_summary = translate(summary, src_lang=source_lang, tgt_lang=target_lang)
    else:
        translated_summary = summary

    return {
        "input_lang": source_lang,
        "original_text": text,
        "summary": summary,
        "translated_summary": translated_summary
    }