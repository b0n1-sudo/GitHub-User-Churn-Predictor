async function predict(){

    const username =

        document

        .getElementById(

            "username"

        )

        .value

        .trim();

    const resultDiv =

        document

        .getElementById(

            "result"

        );

    if(username===""){

        resultDiv.innerHTML=

        `

        <p>

        Please enter a username.

        </p>

        `;

        return;

    }

    resultDiv.innerHTML=

    `

    <p>

    Loading...

    </p>

    `;

    try{

        const response =

        await fetch(

        `http://localhost:8000/predict_user/${username}`

        );

        const data =

        await response.json();

        if(data.error){

            resultDiv.innerHTML=

            `

            <p>

            ${data.error}

            </p>

            `;

            return;

        }

        const percent =

        (

            data.churn_probability

            *100

        )

        .toFixed(0);

        const status =

        data.churned

        ?

        `

        <span

        class="status churned"

        >

        🔴 Churned

        </span>

        `

        :

        `

        <span

        class="status active"

        >

        🟢 Active

        </span>

        `;

        resultDiv.innerHTML=

        `

        <div class="card">

        <h2>

        @${data.username}

        </h2>

        <div class="row">

        <strong>

        Followers:

        </strong>

        ${data.followers}

        </div>

        <div class="row">

        <strong>

        Public repos:

        </strong>

        ${data.public_repos}

        </div>

        <div class="row">

        <strong>

        Days since last activity:

        </strong>

        ${data.days_since_last_activity}

        </div>

        <div class="row">

        <strong>

        Status:

        </strong>

        ${status}

        </div>

        <div class="row">

        <strong>

        Churn probability:

        </strong>

        ${percent}%

        <div class="progress">

        <div

        class="bar"

        style="width:${percent}%"

        >

        </div>

        </div>

        </div>

        </div>

        `;

    }

    catch(error){

        resultDiv.innerHTML=

        `

        <p>

        Connection error

        </p>

        `;

        console.log(error);

    }

}


document

.getElementById(

    "username"

)

.addEventListener(

    "keypress",

    function(event){

        if(

            event.key==="Enter"

        ){

            predict();

        }

    }

);