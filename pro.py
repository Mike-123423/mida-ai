import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,accuracy_score,mean_absolute_error
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
st.set_page_config(
   page_title="MIDA AI",
   page_icon="📊",
   layout="wide",
   initial_sidebar_state="locked"
)
import datetime

# --- PAYMENT PAGE LINK ---
PAYSTACK_LINK = "https://paystack.shop/pay/qag5jj3xra"
with st.expander("📜 Privacy Policy & Terms - Click to Read"):
    st.write("""
    **Privacy Policy - MIDA ai**

    **1. What we collect:** We do not collect your password or bank details. Paystack handles all payments securely.

    **2. Session Protection:** Your access is for this session only. If you close, leave or refresh the page, your access will expire and you will need to pay again. This is to protect you and prevent sharing.

    **3. No Sharing:** Do not share your unlocked session. MIDA ai is for one user per payment.

    **4. Data:** We do not sell your data. We do not share your information with anybody.

    **5. Refund:** Payment is for this session only. No refund after you don unlock.

    © 2026 MIDA ai. All rights reserved.
    """)
if 'paid' not in st.session_state:
    st.session_state.paid = False

if not st.session_state.paid:
    st.warning("🔒 Premium - ₦2000 / Month")
    st.markdown(f"[💳 CLICK HERE TO PAY ₦2000 NOW]({PAYSTACK_LINK})")
    if st.button("✅ I Don Pay - Unlock My App"):
        st.session_state.paid = True
        st.session_state.expiry = str(datetime.date.today() + datetime.timedelta(days=30))
        st.rerun()
    st.stop()

# --- YOUR OLD CODE STARTS FROM HERE --
# ... rest of your MIDA Ai code ...
    st.container()
    st.sidebar.title("Navigation")
    st.sidebar.divider()
    menus = ["home","LinearRegression"]
    selected_page = st.sidebar.radio("Menu",menus)
    # if selected_page == "home":
    st.markdown("""<style>
                .card{background:linear-gradient(11odeg,#c90012,#ed1724,#b80010);padding: 25px; 
                border-radius: 25px;margin-bottom:25px;border: 1px solid #ff333;
                box-shadow: 0 5px 20px rgba(220, 0 , 20 , 0.25);
                background-image:linear-gradient(90deg,rgba(180,0,15,0.65),rgba(0,0,0,.10)),url("TMQA3059.PNG");background-size: cover;
                background-position:center;background-repeat: no repeat;padding: 30px;min-height:130px
                ;border-radius: 20px;border 1px solid #ff3333;}
                </style>""",unsafe_allow_html=True)
    st.markdown("""
            <div class="card">
                <h1> MIDA AI </h1>
                <p style='font-size:20px'> Michael's Intelligent Banking Data Analyst  AI </p>
                </div>
    """,unsafe_allow_html=True)
    if selected_page == "home":
     st.divider()
     st.subheader("Welcome to Michaels Data Analyst AI (MIDA)")
     st.caption("Choose an option from the side bar")
    if selected_page == "LinearRegression":
        st.sidebar.divider()
        file = st.sidebar.file_uploader("Enter A File",type=["csv","xlsx"])
        if file is not None:
            if "df" not in st.session_state:
             st.session_state.df=pd.read_csv(file)
            # dd=st.session_state(df)
             st.write(st.session_state.df.head(10))
             st.session_state.df.drop_duplicates()
             st.subheader("Data Summary")
             st.caption("Statistics")
             summary=st.session_state.df.describe()
             st.write(summary)
             st.caption("Number of Rows$Column")
             column= st.session_state.df.columns.nunique()
             row=len(st.session_state.df)
             rc = {
                "row":[row],
                "column":[column]
                }
             db=pd.DataFrame(rc)
             st.write(db)
             st.caption("Number of Empty Row In A Column")
             null = st.session_state.df.isnull().sum()
             st.write(null)
             if null.sum() > 0:
                opinion = ("yes","no")
                option=st.selectbox("Do you want to drop empty set or fill empty set",opinion)
                if option == "yes":
                    clean = st.button("Enter")
                    if clean:
                        col=st.session_state.df.columns.tolist()
                        selected_column=st.selectbox("select column to be filterd",col)
                        rw=st.session_state.df.dropna(subset=col , inplace=True)
                        info=st.session_state.df.info()
                        st.write(st.session_state.df[selected_column].isnull().sum())
                        st.write(st.session_state.df)
                        st.success("Cleaned successfully")
                elif option == "no":
                    # df = st.session_state.df.copy()
                    col=st.session_state.df.columns.tolist()
                    selected_column=st.selectbox("select column to be filterd",col)
                    row_number = st.number_input("Enter row number for replacement",step=1,min_value=0)
                    value = st.number_input("Enter replacement ",step=0.01,value=0.0)
                    st.session_state.df = st.session_state.df.reset_index(drop=True)
                    # fill=null.fillna(value,"NaN")     
                    st.session_state.df.at[row_number,selected_column] = value
                    st.write(st.session_state.df)
                    

             st.write(null)
             st.caption("GRAPH")
             col=st.session_state.df.columns.tolist()
             selected_x=st.selectbox("Choose x",col)
                    # col=df.columns.tolist()
             selected_y=st.selectbox("Choose y",col)
             dd=pd.DataFrame()
             x = st.session_state.df[[selected_x]]
             y = st.session_state.df[selected_y]
                    # Enter=st.button("Enter")
                    # if Enter:
             scatter_chart=st.scatter_chart(st.session_state.df,x=selected_x,y=selected_y)
             bar=st.bar_chart(st.session_state.df,x=selected_x,y=selected_y)
             st.line_chart(st.session_state.df,x=selected_x,y=selected_y)
             st.area_chart(st.session_state.df,x=selected_x,y=selected_y)
             st.caption("CORRELLATION $ RELATIONSHIP")
             mat=st.session_state.df.corr()
             st.write(mat)
                    
                    
                    
                    
             selected_x=st.multiselect("choose x",st.session_state.df.columns)
             selected_y=st.selectbox("choose y",st.session_state.df.columns)
                    
             x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
             model = LinearRegression()
             model.fit(x_train,y_train)
             y_pred = model.predict(x_test)
             accuracy = r2_score(y_test,y_pred)
             st.caption("ACCURACY OF MODEL")
             st.write(accuracy)
             st.subheader("prediction")
             data = {}
             for col in selected_x:
              data[col] = st.number_input(f"Enter your {col}")
                    # y_pred=df[[data]]
                    # dc = pd.DataFrame(data)
             submit = st.button("submit")
             if submit:
              dc = pd.DataFrame([data])
              dc = dc.reindex(columns=model.feature_names_in_, fill_value= 0)
              y_pred = model.predict(dc)
              st.success(f"prediction:{y_pred}")
              st.write("Download cleaned File")
              st.download_button(label="Download here!",data="csv",file_name=file)
                
                

    st.divider()
    st.write("Customer Service")
    st.link_button("Chat Me on Whatsapp","https://wa.me/2349031493930? text=hello%20Mickypaid%2c%20I%20want%20to%20use%20MIDA")

