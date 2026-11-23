let i = 15

for(i; i >= 0; i--){
    if(i % 2 == 0){
        console.log('bilangan genap ' + i)
    }else if(i % 2 !== 0){
        console.log('bilangan ganjil ' + i)
    }
}

let x = 20

while(x <= 10){
    console.log('data ke - ' + x)
    x--
}

// do while

let z = 1
do {
    console.log('data z ke ' + z)
    z++
}while(z <= 10)