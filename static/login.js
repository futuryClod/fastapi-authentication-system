const form = document.getElementById("loginForm");

form.addEventListener(
    "submit",
    async function(event){
        event.preventDefault();
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const data = {
            email: email,
            password : password
        };
        try{
            const response = await fetch(
                "/login",
                {
                    method: "POST",
                    headers : {
                        "Content-Type" : "application/json"
                    },
                    body: JSON.stringify(data)
                }
            );

            const result = await response.json();
            if (response.ok) {
                alert(result.message);
                window.location.href = "/dashboard";
            } else {
                alert(
                    typeof result.detail === "string"
                    ? result.detail
                    : "Login failed. Please check your details."
                );
            }
        }
        catch(error){
            alert("Unable to complete login. Please try again.");
        }
    }
);