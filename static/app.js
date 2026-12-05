const API = '/api/v1/hall-bookings';
let hallData = {};
let modal;

const $ = id => document.getElementById(id);

// Initialize application
document.addEventListener('DOMContentLoaded', async() => {

    modal = new bootstrap.Modal($('bookingModal'));

    $('eventDate').min = new Date(Date.now() + 86400000)
        .toISOString().slice(0, 10);

    await loadHalls();
    await loadBookings();

    // Hall name dropdown event
    $('hallName').addEventListener('change', updateHallFields);

    // Customer name validation event
    $('customerName').addEventListener('input', function() {

        // Allow only capital letters, small letters and spaces
        this.value = this.value.replace(/[^a-zA-Z ]/g, '');

    });

    // Booking form submission event
    $('bookingForm').addEventListener('submit', saveBooking);

});

// API request function
async function request(url, options = {}) {

    const res = await fetch(url, {
        headers: {
            'Content-Type': 'application/json',
            ...(options.headers || {})
        },
        ...options
    });

    if (res.status === 204) return null;

    const data = await res.json().catch(() => ({}));

    if (!res.ok) {
        throw new Error(data.message || 'Request failed.');
    }

    return data;
}

// Display message
function showMessage(msg, type = 'success') {

    $('message').className = 'alert alert-' + type;
    $('message').textContent = msg;

    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });

}

// Load hall details
async function loadHalls() {

    hallData = await request(API + '/halls');

    $('hallName').innerHTML =
        '<option value="">Choose a hall</option>' +
        Object.entries(hallData).map(([name, v]) =>
            `<option value="${esc(name)}">
                ${esc(name)} — ₹${Number(v.rentAmount).toLocaleString('en-IN')}
            </option>`
        ).join('');

}

// Update hall capacity and rent
function updateHallFields() {

    const h = hallData[$('hallName').value];

    $('hallCapacity').value = h ? h.capacity : '';

    $('rentAmount').value = h ?
        '₹ ' + Number(h.rentAmount).toLocaleString('en-IN') :
        '';

}

// Load all bookings
async function loadBookings() {

    try {
        render(await request(API));
    } catch (e) {
        showMessage(e.message, 'danger');
    }

}

// Display booking records
function render(rows) {

    $('rowCount').textContent = rows.length + ' record(s)';
    $('totalCount').textContent = rows.length;

    $('confirmedCount').textContent =
        rows.filter(x => x.bookingStatus === 'CONFIRMED').length;

    $('pendingCount').textContent =
        rows.filter(x => x.bookingStatus === 'PENDING').length;

    $('bookingRows').innerHTML = rows.length ?
        rows.map(b => `
            <tr>
                <td>#${b.bookingId}</td>
                <td class="fw-semibold">${esc(b.customerName)}</td>
                <td>${esc(b.hallName)}</td>
                <td>${b.eventDate}</td>
                <td>${b.hallCapacity}</td>
                <td>₹${Number(b.rentAmount).toLocaleString('en-IN')}</td>
                <td>
                    <span class="status status-${b.bookingStatus}">
                        ${b.bookingStatus}
                    </span>
                </td>
                <td>
                    <button class="action-btn action-edit"
                        onclick="editBooking(${b.bookingId})">
                        Edit
                    </button>

                    <button class="action-btn action-cancel"
                        onclick="cancelBooking(${b.bookingId})"
                        ${b.bookingStatus === 'CANCELLED' ? 'disabled' : ''}>
                        Cancel
                    </button>

                    <button class="action-btn action-delete"
                        onclick="deleteBooking(${b.bookingId})">
                        Delete
                    </button>
                </td>
            </tr>
        `).join('') :
        `
            <tr>
                <td colspan="8" class="text-center text-secondary py-4">
                    No bookings found.
                </td>
            </tr>
        `;

}

// Escape HTML characters
function esc(s) {

    return String(s).replace(/[&<>"']/g, c => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
    }[c]));

}

// Open new booking form
function openNew() {

    $('bookingForm').reset();

    $('bookingId').value = '';
    $('modalTitle').textContent = 'Create booking';

    $('eventDate').min = new Date(Date.now() + 86400000)
        .toISOString().slice(0, 10);

    updateHallFields();

    modal.show();

}

// Edit existing booking
async function editBooking(id) {

    try {

        const b = await request(API + '/' + id);

        $('bookingId').value = b.bookingId;
        $('customerName').value = b.customerName;
        $('hallName').value = b.hallName;

        updateHallFields();

        $('eventDate').value = b.eventDate;
        $('bookingStatus').value = b.bookingStatus;

        $('modalTitle').textContent = 'Edit booking #' + id;

        modal.show();

    } catch (e) {
        showMessage(e.message, 'danger');
    }

}

// Create or update booking
async function saveBooking(e) {

    e.preventDefault();

    const id = $('bookingId').value;

    const customerName = $('customerName').value.trim();

    // Validate customer name before submission
    if (!/^[a-zA-Z ]+$/.test(customerName)) {
        showMessage(
            'Customer name must contain only letters and spaces.',
            'danger'
        );
        return;
    }

    const h = hallData[$('hallName').value];

    if (!h || h.capacity <= 50) {
        showMessage(
            'Choose a valid hall with capacity greater than 50.',
            'danger'
        );
        return;
    }

    const dto = {
        customerName: customerName,
        hallName: $('hallName').value,
        eventDate: $('eventDate').value,
        hallCapacity: h.capacity,
        rentAmount: h.rentAmount,
        bookingStatus: $('bookingStatus').value
    };

    try {

        await request(id ? API + '/' + id : API, {
            method: id ? 'PUT' : 'POST',
            body: JSON.stringify(dto)
        });

        modal.hide();

        showMessage(
            id ?
            'Booking updated successfully.' :
            'Booking created successfully.'
        );

        await loadBookings();

    } catch (err) {
        showMessage(err.message, 'danger');
    }

}

// Cancel booking
async function cancelBooking(id) {

    if (!confirm(
            'Are you sure you want to CANCEL this booking? The booking record will remain in the system.'
        )) return;

    try {

        const b = await request(API + '/' + id);

        b.bookingStatus = 'CANCELLED';

        await request(API + '/' + id, {
            method: 'PUT',
            body: JSON.stringify(b)
        });

        showMessage('Booking cancelled.');

        await loadBookings();

    } catch (e) {
        showMessage(e.message, 'danger');
    }

}

// Delete booking
async function deleteBooking(id) {

    if (!confirm(
            'Are you sure you want to PERMANENTLY DELETE booking #' + id + '? This cannot be undone.'
        )) return;

    try {

        await request(API + '/' + id, {
            method: 'DELETE'
        });

        showMessage('Booking deleted.');

        await loadBookings();

    } catch (e) {
        showMessage(e.message, 'danger');
    }

}

// Filter bookings by event dates
async function reportDates() {

    const s = $('startDate').value;
    const e = $('endDate').value;

    if (!s || !e) {
        showMessage(
            'Select both start and end dates.',
            'warning'
        );
        return;
    }

    try {

        render(await request(
            `${API}/reports/dates?start=${s}&end=${e}`
        ));

    } catch (err) {
        showMessage(err.message, 'danger');
    }

}

// Filter bookings by hall capacity
async function reportCapacity() {

    const c = Number($('minCapacity').value);

    if (c <= 50) {
        showMessage(
            'Capacity must be greater than 50.',
            'warning'
        );
        return;
    }

    try {

        render(await request(
            `${API}/reports/capacity?minCapacity=${c}`
        ));

    } catch (e) {
        showMessage(e.message, 'danger');
    }

}

// Filter bookings by status
async function reportStatus() {

    const s = $('filterStatus').value;

    if (!s) {
        loadBookings();
        return;
    }

    try {

        render(await request(
            `${API}/reports/status?status=${s}`
        ));

    } catch (e) {
        showMessage(e.message, 'danger');
    }

}