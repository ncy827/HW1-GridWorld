let gridSize = 5

let startSet = false
let endSet = false
let obstacleCount = 0


function createGrid(){

gridSize = parseInt(document.getElementById("size").value)

if(!gridSize){
alert("Please enter a grid size")
return
}

fetch("/create_grid",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({n:gridSize})
})

const grid = document.getElementById("grid")

grid.style.gridTemplateColumns=`repeat(${gridSize},70px)`

grid.innerHTML=""

document.getElementById("title").innerText=
gridSize+" x "+gridSize+" Square"

startSet=false
endSet=false
obstacleCount=0


for(let i=0;i<gridSize*gridSize;i++){

let cell=document.createElement("div")

cell.className="cell"

cell.dataset.id=i+1

cell.innerHTML=`<div class="id">${i+1}</div>`

cell.onclick=function(){
clickCell(cell)
}

grid.appendChild(cell)

}

}


function clickCell(cell){

if(!startSet){

cell.classList.add("start")
startSet=true
return
}

if(!endSet){

cell.classList.add("end")
endSet=true
return
}

if(obstacleCount < gridSize-2){

cell.classList.add("obstacle")
obstacleCount++

}

}


function generatePolicy(){

fetch("/generate_policy")

.then(res=>res.json())

.then(policy=>{

const cells=document.querySelectorAll(".cell")

let index=0

for(let i=0;i<gridSize;i++){

for(let j=0;j<gridSize;j++){

let id=cells[index].dataset.id

if(!cells[index].classList.contains("obstacle")){

cells[index].innerHTML=
`<div class="id">${id}</div>
<div class="policy">${policy[i][j]}</div>`

}

index++

}

}

})

}


function evaluatePolicy(){

fetch("/policy_evaluation")

.then(res=>res.json())

.then(data=>{

let V=data.V
let policy=data.policy

const cells=document.querySelectorAll(".cell")

let index=0

for(let i=0;i<gridSize;i++){

for(let j=0;j<gridSize;j++){

let id=cells[index].dataset.id

let arrow=policy[i][j]

let value=V[i][j].toFixed(2)

cells[index].innerHTML=
`<div class="id">${id}</div>
<div class="policy">${arrow}</div>
<div class="value">${value}</div>`

index++

}

}

})

}