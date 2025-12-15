import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. Configuração da Pagina
st.set_page_config(
    page_title="Realister AI",
    layout="wide",
    page_icon="✨"
)

# 2. Estilos CSS (Tema Dark)
st.markdown("""
<style>
.stApp { background-color: #0e1117; color: #fafafa; }
.stButton>button { 
    background: #d97706; 
    color: white; 
    border-radius: 8px;
    font-weight: bold;
}
/* Caixa de Upload estilizada */
[data-testid='stFileUploader'] {
    border: 1px dashed #4b5563;
    padding: 20px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 3. Barra Lateral (API Key)
with st.sidebar:
    st.title("⚙️ Setup")
    api_key = st.text_input("Sua Google API Key:", type="password")
    st.info("Modelo: gemini-flash-latest")
    st.markdown("---")
    st.caption("Roda direto no GitHub Codespaces")

# 4. Função de Transformação
def gerar_descricao(imagem, prompt_user, key):
    if not key: return "Erro: API Key não detectada."
    
    try:
        genai.configure(api_key=key)
        
        # Modelo Estável e Gratuito
        model = genai.GenerativeModel('models/gemini-flash-latest')
        
        # Prompt quebrado em linhas curtas
        p1 = "Atue como Diretor de Arte."
        p2 = "Analise esta imagem de anime."
        p3 = "Descreva uma versão LIVE ACTION ultra realista."
        p4 = "Detalhes obrigatórios: iluminação cinemática, pele 8k."
        p5 = "Não use termos como desenho, anime ou ilustração."
        
        full_prompt = f"{p1} {p2} {p3} {p4} {p5}"
        
        if prompt_user:
            full_prompt += f"\nDetalhes extras: {prompt_user}"
            
        response = model.generate_content([full_prompt, imagem])
        return response.text
        
    except Exception as e:
        return f"Erro Técnico: {str(e)}"

# 5. Interface Principal
st.title("✨ Realister AI Web")
st.markdown("### Transforme Anime em Descrição Realista")

col_esq, col_dir = st.columns(2)

# Upload
upload_arq = st.sidebar.file_uploader("Arraste sua imagem", type=['png','jpg','jpeg'])

# Lado Esquerdo: Preview
with col_esq:
    st.subheader("🖼️ Original")
    if upload_arq:
        img_pil = Image.open(upload_arq)
        st.image(img_pil, use_container_width=True)
        
        input_user = st.text_input("Detalhes Específicos (Ex: Chuva, Noite)")
        btn_acao = st.button("GERAR DESCRIÇÃO REALISTA ⚡")

# Lado Direito: Resultado
with col_dir:
    st.subheader("📝 Prompt Realista")
    
    if upload_arq and 'btn_acao' in locals() and btn_acao:
        if not api_key:
            st.error("⚠️ Você precisa colar a API Key na barra lateral!")
        else:
            with st.spinner('A IA está imaginando a cena...'):
                resultado = gerar_descricao(img_pil, input_user, api_key)
                
                if "Erro" in resultado:
                    st.error(resultado)
                else:
                    st.success("Sucesso! Copie abaixo:")
                    st.code(resultado, language="text")
                    st.caption("Dica: Cole este texto no Midjourney, Leonardo AI ou Stable Diffusion.")
