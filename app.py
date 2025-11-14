from joblib import load
import streamlit as st
import pandas as pd

modelo = load('best_model.pkl')

st.title("Simulador de Aprovação de Empréstimo")

sexo = st.radio("Sexo:", ['Masculino', 'Feminino'], index=None)
dependentes = st.selectbox("Número de dependentes:", ['0', '1', '2', '3'], index=None)
casado = st.radio("Você é casado?:", ['Sim', 'Não'], index=None)
rendimento = st.number_input("Rendimento mensal:", min_value=0)
autonomo = st.radio("Você é autônomo?:", ['Sim', 'Não'], index=None)
educacao = st.radio("Nível de educação:", ['Graduado', 'Não Graduado'], index=None)
valor_emprestimo = st.number_input("Valor do empréstimo:", min_value=0)

if st.button("Enviar"):
    
    input_data = pd.DataFrame({
        'Gender': ['Male' if sexo == 'Masculino' else 'Female'],
        'Dependents': [dependentes],
        'Married': ['Yes' if casado == 'Sim' else 'No'],
        'Education': ['Graduate' if educacao == 'Graduado' else 'Not Graduate'],
        'Self_Employed': ['Yes' if autonomo == 'Sim' else 'No'],
        'ApplicantIncome': [rendimento],
        'LoanAmount': [valor_emprestimo]
    })
    
    try:
        
        probabilidade = modelo.predict_proba(input_data)[0][1]
        predicao = modelo.predict(input_data)[0]
        
        percentual = probabilidade * 100
        status = "Aprovado" if predicao == 1 else "Negado"
        
        st.markdown("---")
        st.subheader("Resultado da Análise")
        
        if percentual >= 70:
            st.success(f"**Probabilidade de aprovação: {percentual:.2f}%**")
        elif percentual >= 50:
            st.warning(f"**Probabilidade de aprovação: {percentual:.2f}%**")
        else:
            st.error(f"**Probabilidade de aprovação: {percentual:.2f}%**")
        
        st.info(f"**Decisão: {status}**")
        
    except Exception as e:
        st.error(f"Erro: {str(e)}")