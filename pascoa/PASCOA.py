<!DOCTYPE html>
<html lang="pt-br">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Chocolate Premium | Promoção de Páscoa</title>

<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Poppins:wght@300;400;500&display=swap" rel="stylesheet">

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
}

body{

font-family:'Poppins',sans-serif;
background:#1f120c;
color:white;

}

/* NAVBAR */

.navbar{

background:#3b2316;
padding:18px;
text-align:center;
font-family:'Cinzel',serif;
font-size:32px;
color:#f3d28a;

}

/* FRETE */

.frete{

background:#f3d28a;
color:#000;
text-align:center;
padding:12px;
font-weight:bold;

}

/* BANNER */

.banner{

background:url("https://images.unsplash.com/photo-1587241321921-91a834d6d191") center/cover;

padding:160px 20px;

text-align:center;

}

.banner h1{

font-size:52px;
font-family:'Cinzel',serif;

}

.banner p{

font-size:22px;
margin-top:10px;

}

/* PREÇO */

.preco{

text-align:center;
margin-top:30px;

}

.preco h2{

font-size:44px;
color:#f3d28a;

}

/* CONTADOR */

.contador{

text-align:center;
font-size:26px;
margin-top:10px;

}

/* PRODUTOS */

.produtos{

display:flex;
justify-content:center;
flex-wrap:wrap;
gap:30px;
padding:50px 20px;

}

.card{

background:white;
color:black;
width:300px;
border-radius:12px;
overflow:hidden;
box-shadow:0 8px 20px rgba(0,0,0,0.5);

}

.card img{

width:100%;

}

.card-body{

padding:20px;
text-align:center;

}

.card-body h3{

font-family:'Cinzel',serif;

}

.valor{

color:#c40000;
font-size:30px;
font-weight:bold;

}

.btn{

margin-top:15px;
width:100%;
padding:14px;
border:none;
background:#f3d28a;
font-size:18px;
font-weight:bold;
cursor:pointer;
border-radius:6px;

}

.btn:hover{

background:#e2bc6c;

}

/* POPUP COMPRA */

.popup{

position:fixed;
bottom:20px;
left:20px;
background:white;
color:black;
padding:15px;
border-radius:10px;
box-shadow:0 5px 20px rgba(0,0,0,0.4);
display:none;
font-size:14px;

}

/* FOOTER */

footer{

background:#3b2316;
padding:30px;
text-align:center;
margin-top:40px;

}

</style>

</head>

<body>

<div class="navbar">
Chocolate Premium
</div>

<div class="frete">
🚚 FRETE GRÁTIS PARA TODO BRASIL
</div>

<section class="banner">

<h1>Promoção de Páscoa</h1>
<p>Ovos de chocolate extremamente recheados</p>

</section>

<div class="preco">

<h2>2 OVOS GRANDES POR R$29,99</h2>

</div>

<div class="contador">

⏳ Oferta termina em: <span id="tempo"></span>

</div>

<section class="produtos">

<div class="card">

<img src="https://images.unsplash.com/photo-1614707267537-b85aaf00c4b7">

<div class="card-body">

<h3>Ovo Gourmet Recheado</h3>

<p>Chocolate premium com recheio escorrendo.</p>

<p class="valor">R$29,99</p>

<button class="btn" onclick="comprar()">
Comprar Agora
</button>

</div>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1606312619070-d48b4c652a52">

<div class="card-body">

<h3>Ovo Extra Recheado</h3>

<p>Casca grossa com muito recheio.</p>

<p class="valor">R$29,99</p>

<button class="btn" onclick="comprar()">
Comprar Agora
</button>

</div>

</div>

</section>

<footer>

Pagamento seguro via PIX • Entrega garantida

</footer>

<div class="popup" id="popup"></div>

<script>

/* BOTÃO */

function comprar(){

window.location.href="https://pay.kiwify.com.br/lUYM861"

}

/* CONTADOR */

var tempo = 900;

function contador(){

var m = Math.floor(tempo/60);
var s = tempo%60;

document.getElementById("tempo").innerHTML = m+"m "+s+"s";

tempo--;

if(tempo<0){
tempo=900;
}

}

setInterval(contador,1000);

/* ALERTA DE COMPRA */

var nomes=["Carlos","Ana","Marcos","Lucas","Fernanda","Rafael","Juliana"];

function popup(){

var nome=nomes[Math.floor(Math.random()*nomes.length)];

var box=document.getElementById("popup");

box.innerHTML="🛒 "+nome+" acabou de comprar 2 ovos";

box.style.display="block";

setTimeout(()=>{

box.style.display="none";

},4000);

}

setInterval(popup,7000);

</script>

</body>

</html>