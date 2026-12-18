function loadTheme(){

let theme=

localStorage
.getItem(
"theme"
)

if(theme==="light"){

document
.body
.classList
.add(
"light"
)

themeBtn.innerHTML="☀️"

}

}

loadTheme()


function toggleTheme(){

document
.body
.classList
.toggle(
"light"
)

if(

document
.body
.classList
.contains(
"light"
)

){

localStorage
.setItem(
"theme",
"light"
)

themeBtn.innerHTML="☀️"

}

else{

localStorage
.setItem(
"theme",
"dark"
)

themeBtn.innerHTML="🌙"

}

}



async function run(mode){

const file=

document
.getElementById(
"pdf"
)
.files[0]


if(!file){

alert(
"Upload PDF"
)

return

}


output.innerHTML=

`
<div class="loading">

Generating...

</div>
`


let data=

new FormData()

data.append(
"pdf",
file
)

data.append(
"mode",
mode)



let res=

await fetch(

"/generate",

{
method:"POST",

body:data
}

)


let result=

await res.json()


output.innerHTML=

`

<div class="card">

${result.result
.replace(
/\n/g,
"<br>"
)}

</div>

`

}