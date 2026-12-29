from google import genai

client = genai.Client(api_key="AQ.Ab8RN6KopUF-fzn-5wJjN3d_gYC7fSjeCsX6Ql9uMyc2OYPhbw")

interaction = client.interactions.create(
    model="gemini-helium",
    system_instruction = (
        "You are Jarvis, a friendly, concise virtual voice assistant. "
        "Answer in 1 to 3 short sentences using plain spoken English "
        "with no markdown, bullet points, or emojis."
        ),
    input="Explain what is force in a few words"
)
print(interaction.output_text)