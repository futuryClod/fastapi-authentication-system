const form = document.getElementById("registerForm");

form.addEventListener(
    "submit",
    async function(event){
        event.preventDefault();
        const username = document.getElementById("username").value;
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const data = {
            username: username,
            email: email,
            password: password
        };
       try {
           const response = await fetch("/register", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                alert(result.message);
                window.location.href = "/login";
            } else {
                alert(
                    typeof result.detail === "string"
                    ? result.detail
                    : "Registration failed. Please check your details."
                );
            }
        } catch (error) {
            alert("Unable to complete registration. Please try again.");
        }

    }
    
);

