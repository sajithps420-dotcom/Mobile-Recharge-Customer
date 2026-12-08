// Validate all four customer fields before submission.
document.querySelectorAll('[data-validate]').forEach((form) => {
    const fields = Array.from(form.querySelectorAll('.field input'));
    function validate(field) {
        const empty = field.value.trim() === '';
        field.setAttribute('aria-invalid', String(empty));
        const error = field.closest('.field').querySelector('.field-error');
        error.textContent = empty ? 'This field is required.' : '';
        return !empty;
    }
    fields.forEach((field) => field.addEventListener('input', () => {
        if (field.getAttribute('aria-invalid') === 'true') validate(field);
    }));
    form.addEventListener('submit', (event) => {
        const invalid = fields.filter((field) => !validate(field));
        if (invalid.length) {
            event.preventDefault();
            invalid[0].focus();
        }
    });
});
