#pip install streamlit
import streamlit as st
import pandas as pd

df= pd.DataFrame([
                    ["ChatGPT (OpenAI)","Midjourney","ElevenLabs","Runway (Gen-3 Alpha)"],
                    ["Claude (Anthropic)","DALL-E 3","Adobe Podcast","Sora (OpenAI)"],
                    ["Perplexity AI","Adobe Firefly","Suno AI","Synthesia"],
                    ["Jasper AI","Stable Diffusion (v3.5)","Murf AI","HeyGen"],
                    ["Grammarly","Canva Magic Studio","Lalal.ai","Pika (Pika 1.5)"],
                    ["Writesonic","Ideogram 2.0","Otter.ai","Descript"],
                    ["Copy.ai","Leonardo.ai","AIVA","Luma Dream Machine"],
                    ["Notion AI","Flux.1","Krisp","InVideo AI"],
                    ["QuillBot","Magnific AI","Udio","Pictory"],
                    ["DeepSeek","Recraft","Speechify","Kling AI"]
                    ],
                    columns=["Text Format","Image Format","Audio Format","Video Format"]
                 )
st.write("The top 10 AI Tools in different format is given below:")
st.table(df)
