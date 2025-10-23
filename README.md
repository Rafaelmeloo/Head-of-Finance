# 💎 Head of Finance 
## 📘 Sobre o Projeto  
O **Head of Finance** é um aplicativo desktop desenvolvido em **Python** para auxiliar no **gerenciamento de renda e controle de despesas pessoais**.  
Ele permite registrar despesas categorizadas, calcular automaticamente o saldo mensal e exibir **gráficos interativos** que mostram a distribuição dos gastos e a evolução financeira ao longo do tempo.  

A principal motivação para este projeto é oferecer uma **ferramenta prática, intuitiva e visualmente moderna**, que ajuda o usuário a entender melhor seus hábitos financeiros e tomar decisões mais conscientes sobre seu orçamento.

---

## 🧩 Tecnologias Implementadas  

### 🎨 Interface Gráfica (Frontend)  
- **Tkinter** → Biblioteca nativa do Python para criação de interfaces gráficas.  
- **ttkbootstrap** → Extensão moderna do Tkinter com temas estilizados e design responsivo, usada para dar ao app um visual profissional e agradável.  

### 📊 Visualização de Dados (Dashboard)  
- **Matplotlib** → Biblioteca utilizada para gerar gráficos dinâmicos diretamente na interface.  
  - **Gráfico de Pizza:** Exibe a distribuição das despesas por categoria (Fixas, Variáveis e Extras).  
  - **Gráfico de Linha:** Mostra a evolução do saldo acumulado conforme os cálculos são realizados.  

### ⚙️ Backend (Lógica do Sistema)  
- **Python 3.10+** → Linguagem base do projeto.  
- **Paradigma Orientado a Objetos (POO)** → Toda a lógica do sistema é organizada dentro da classe `GestaoFinanceiraApp`, facilitando a manutenção e expansão futura do projeto.  

---

## 🚀 Funcionalidades Principais  
✅ Registro de salário mensal.  
✅ Adição de despesas com nome, valor e categoria.  
✅ Cálculo automático de saldo e saldo acumulado.  
✅ Visualização de gráficos interativos (pizza e linha).  
✅ Remoção de despesas cadastradas.  
✅ Interface responsiva, intuitiva e com tema profissional.  

---

## 🗺️ Roadmap do Projeto  

### Fase 1: Estrutura e Interface  
- [x] Criação da interface gráfica principal (Tkinter + ttkbootstrap).  
- [x] Campos para salário e inserção de despesas.  
- [x] Implementação da listagem de despesas (Treeview).  

### Fase 2: Funcionalidades Financeiras  
- [x] Cálculo do saldo e saldo acumulado.  
- [x] Exibição de mensagens informativas com resumo financeiro.  

### Fase 3: Dashboard Interativo  
- [x] Criação dos gráficos de pizza e linha com Matplotlib.  
- [x] Atualização automática dos gráficos após cada cálculo.  

### Fase 4: Recursos Avançados (em desenvolvimento)  
- [ ] Exportar relatórios em PDF ou CSV.  
- [ ] Salvar dados localmente (SQLite).  
- [ ] Implementar filtros por período e categoria.  
- [ ] Adicionar opção de tema escuro.  

---

## ⚡ Como Executar o Projeto  

### 1️⃣ Instalar dependências  
Abra o terminal do Visual Studio Code e execute:  

pip install ttkbootstrap matplotlib

## 👨‍💻 Autor e Contribuidores  

**Rafael Melo** – Desenvolvedor principal e responsável pelo projeto.  
📧 Contato: [rafanicomeloo@gmail.com]  
💼 Projeto criado para fins educacionais e aprimoramento em **Python, GUI e Visualização de Dados**.  

Se você deseja contribuir para este projeto, pode entrar em contato para sugestões, melhorias ou novos recursos.
