let logoutbtn = document.getElementById('logout')

logoutbtn.onclick = (e) =>{
    let bool = confirm("Are you sure?")
    if(!bool){
        e.preventDefault()
    }
}