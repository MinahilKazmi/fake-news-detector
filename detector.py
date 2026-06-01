def analyze_headline(headline):
    fake_signals = [
        "shocking", "miracle", "secret", "they don't want you to know",
        "banned", "hoax", "conspiracy", "cure", "100%", "guaranteed",
        "aliens", "government hiding", "exposed", "wake up",
        "scientists baffled", "overnight", "instantly"
    ]
    
    real_signals = [
        "study finds", "research shows", "according to",
        "scientists say", "report", "survey", "data shows",
        "government says", "officially", "confirmed"
    ]
    
    headline_lower = headline.lower()
    
    fake_count = sum(1 for word in fake_signals if word in headline_lower)
    real_count = sum(1 for word in real_signals if word in headline_lower)
    
    if fake_count > real_count:
        verdict = "LIKELY FAKE"
        confidence = "High" if fake_count >= 2 else "Medium"
    elif real_count > fake_count:
        verdict = "LIKELY REAL"
        confidence = "High" if real_count >= 2 else "Medium"
    else:
        verdict = "UNCERTAIN"
        confidence = "Low"
    
    return verdict, confidence, fake_count, real_count

print("=================================")
print("   AI FAKE NEWS DETECTOR")
print("=================================\n")

while True:
    headline = input("Enter headline (or 'quit' to exit): ")
    
    if headline.lower() == "quit":
        print("Goodbye!")
        break
    
    verdict, confidence, fake_count, real_count = analyze_headline(headline)
    
    print("\n--- ANALYSIS RESULT ---")
    print(f"VERDICT: {verdict}")
    print(f"CONFIDENCE: {confidence}")
    print(f"Fake signals found: {fake_count}")
    print(f"Real signals found: {real_count}")
    print("-----------------------\n")