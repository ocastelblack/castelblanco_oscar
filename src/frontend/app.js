const API_URL = "http://127.0.0.1:5000";

let allPolicies = [];


async function loadPolicies() {


    const response = await fetch(
        `${API_URL}/policies/`
    );

    const policies = await response.json();

    allPolicies = policies;

    renderMetrics(policies);

    renderTable(policies);


}

function filterPolicies() {


    const filter = document.getElementById(
        "status-filter"
    ).value;

    if (filter === "all") {
        renderTable(allPolicies);
        return;
    }

    const filtered = allPolicies.filter(
        policy => policy.status === filter
    );

    renderTable(filtered);


}

function getDaysBadge(days) {

    if (days < 0) {
        return `
        <span class="badge bg-danger">
            ${Math.abs(days)} days overdue
        </span>`;
    }

    if (days <= 7) {
        return `
        <span class="badge bg-warning text-dark">
            +${days} days
        </span>`;
    }

    return `
    <span class="badge bg-success">
        +${days} days
    </span>`;
}



function renderMetrics(policies) {


    const expiring = policies.filter(
        p => p.status === "expiring_soon"
    ).length;

    const grace = policies.filter(
        p => p.status === "grace_period"
    ).length;

    const lost = policies.filter(
        p => p.status === "lost"
    ).length;

    const managed = policies.filter(
        p => p.is_managed
    ).length;

    document.getElementById(
        "expiring-count"
    ).innerText = expiring;

    document.getElementById(
        "grace-count"
    ).innerText = grace;

    document.getElementById(
        "lost-count"
    ).innerText = lost;

    document.getElementById(
        "managed-count"
    ).innerText = managed;


}

function getStatusBadge(status) {

    if (status === "expiring_soon") {
        return `<span class="badge bg-warning">
        Expiring Soon
    </span>`;
    }

    if (status === "grace_period") {
        return `<span class="badge bg-danger">
        Grace Period
    </span>`;
    }

    if (status === "lost") {
        return `<span class="badge bg-dark">
        Lost
    </span>`;
    }

    return `<span class="badge bg-success">
    Active
</span>`;


}

function renderTable(policies) {

    const table = document.getElementById(
        "policies-table"
    );

    table.innerHTML = "";

    policies.forEach(policy => {

        const managed = policy.is_managed
            ? "✅"
            : "❌";

        let priorityBadge = "";

        if (policy.priority === 1) {
            priorityBadge = `         <span class="badge bg-danger">
            HIGH         </span>
            `;
        }
        else if (policy.priority === 2) {
            priorityBadge = `         <span class="badge bg-warning">
            MEDIUM         </span>
            `;
        }
        else {
            priorityBadge = `         <span class="badge bg-success">
            LOW         </span>
            `;
        }

        const lastManagement = policy.last_management_at
            ? new Date(
                policy.last_management_at
            ).toLocaleString()
            : "No management";


        const row = `
                    <tr>

                        <td>
                            ${priorityBadge}
                        </td>

                        <td>
                            ${policy.client_name}
                        </td>

                        <td>
                            ${policy.policy_type}
                        </td>

                        <td>
                            ${policy.expiration_date}
                        </td>

                        <td>
                            ${getDaysBadge(
                                policy.days_to_expiration
                            )}
                        </td>

                        <td>
                            ${getStatusBadge(policy.status)}
                        </td>

                        <td class="managed-check">
                            ${managed}
                        </td>

                        <td>
                            ${lastManagement}
                        </td>

                        <td>
                            <button
                                class="btn btn-sm btn-primary mb-1"
                                onclick="managePolicy(${policy.id})"
                            >
                                Manage
                            </button>

                            <button
                                class="btn btn-sm btn-success"
                                onclick="renewPolicy(${policy.id})"
                            >
                                Renew
                            </button>
                        </td>

                    </tr>
                    `;

        table.innerHTML += row;
    });


}

async function managePolicy(policyId) {


    const notes = prompt(
        "Management notes:"
    );

    if (!notes) {
        return;
    }

    await fetch(
        `${API_URL}/managements/`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                policy_id: policyId,
                action: "phone_call",
                notes: notes
            })
        }
    );

    loadPolicies();


}

async function renewPolicy(policyId) {

    const newDate = prompt(
        "New expiration date (YYYY-MM-DD):"
    );

    if (!newDate) {
        return;
    }

    await fetch(
        `${API_URL}/policies/${policyId}/renew`,
        {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                expiration_date: newDate
            })
        }
    );

    loadPolicies();

}


loadPolicies();
