const button = document.getElementById("logout-button");

button.addEventListener("click",
    async function (event) {
        try{
            const response = await fetch("/logout",{
            method : "POST"
            }
            );

            const result = await response.json();

            if(response.ok){
            alert(result.message);
            window.location.href = "/login";
            }
             else{
                alert("Logout Failed");
            }
        }
        catch(error){
            alert("Unable to logout. Please try again.")
        }
    }
);