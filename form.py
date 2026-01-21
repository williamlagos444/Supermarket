# Super mercado Will
import streamlit as st
import pandas as pd

# ---------------- CONFIGURACIÓN ----------------
st.set_page_config(page_title="Supermercado Will", layout="centered")

# ---------------- ESTILOS HTML / CSS ----------------
st.markdown("""
<style>
body {
    background-color: #f2f2f2;
}

.titulo {
    color: #2ecc71;
    font-size: 40px;
    font-weight: bold;
    text-align: center;
}

.subtitulo {
    color: #34495e;
    font-size: 18px;
    text-align: center;
    margin-bottom: 30px;
}

.tarjeta {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- ENCABEZADO ----------------
st.markdown("<div class='titulo'>🛒 Supermercado Will</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitulo'>Sistema de ventas y facturación</div>", unsafe_allow_html=True)

# ---------------- VARIABLES ----------------
ISV_bebida = 0.18
ISV = 0.15

def calcular_subtotal(nombre_producto, precio_producto, cantidad_producto, tipo_impuesto):
    subtotal = float(precio_producto) * float(cantidad_producto)

    if tipo_impuesto == "bebida":
        impuesto = subtotal * ISV_bebida
    else:
        impuesto = subtotal * ISV

    nueva_fila = {
        "Producto": nombre_producto,
        "Precio": precio_producto,
        "Cantidad": cantidad_producto,
        "SubTotal": subtotal,
        "Impuesto": impuesto,
        "Total": subtotal + impuesto
    }

    st.session_state.table_data = pd.concat(
        [st.session_state.table_data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

# ---------------- SESIÓN ----------------
if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "SubTotal", "Impuesto", "Total"]
    )

def limpiar_formulario():
    st.session_state.producto_nombre = ""
    st.session_state.producto_precio = 0.0
    st.session_state.producto_cantidad = 1

# ---------------- FORMULARIO ----------------
st.markdown("<div class='tarjeta'>", unsafe_allow_html=True)

with st.form("producto_form"):
    producto_nombre = st.text_input("Nombre del producto", key="producto_nombre")
    producto_precio = st.number_input("Precio del producto", min_value=0.0, key="producto_precio")
    producto_cantidad = st.number_input("Cantidad", min_value=1, key="producto_cantidad")
    tipo_impuesto = st.selectbox("Tipo de ISV", ["Otros", "bebida"])

    col1, col2 = st.columns(2)
    with col1:
        comprar = st.form_submit_button("🛒 Comprar producto")
    with col2:
        st.form_submit_button("🧹 Limpiar", on_click=limpiar_formulario)

st.markdown("</div>", unsafe_allow_html=True)

if comprar:
    calcular_subtotal(producto_nombre, producto_precio, producto_cantidad, tipo_impuesto)

# ---------------- TABLA ----------------
st.markdown("<div class='tarjeta'>", unsafe_allow_html=True)
st.subheader("📋 Productos en el carrito")
st.dataframe(st.session_state.table_data, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- TOTAL ----------------
if st.button("💰 Calcular total a pagar"):
    total = st.session_state.table_data["Total"].sum()
    st.success(f"Total a pagar: L. {total:.2f}")

# ---------------- FACTURA ----------------
if st.button("🧾 Generar factura"):
    if st.session_state.table_data.empty:
        st.warning("No hay productos para generar factura")
    else:
        st.markdown("<div class='tarjeta'>", unsafe_allow_html=True)
        st.subheader("Factura de compra")

        df = st.session_state.table_data.copy()
        st.dataframe(df[["Producto", "Cantidad", "Precio"]])

        st.write(f"**Subtotal:** L. {df['SubTotal'].sum():.2f}")
        st.write(f"**Impuestos:** L. {df['Impuesto'].sum():.2f}")
        st.write(f"**Total a pagar:** L. {df['Total'].sum():.2f}")

        st.markdown("</div>", unsafe_allow_html=True)