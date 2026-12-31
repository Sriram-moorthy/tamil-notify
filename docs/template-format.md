# Template format

## Purpose

Templates are the English notification messages that this project translates to Tamil. Each one carries the message, when it is sent, and fake values for its placeholders, so that developers, translators and tests all work from the same definition.

## File layout

English templates live in `templates/en.json`. The file is **UTF-8** (without a BOM), indented with 2 spaces. Write characters such as `₹` directly, not as `\u20b9` escapes. Scripts that rewrite the file must open it with `encoding="utf-8"` and use `ensure_ascii=False`.

The file is one JSON object. Each key is a template id and each value is a template. An id must be unique and match `^[a-z][a-z0-9_]*$`, for example `order_shipped`.

## Fields

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `text` | string | yes | The English message, with placeholders. |
| `category` | string | yes | One of the allowed categories. |
| `description` | string | yes | One line saying when the message is sent. |
| `sample_data` | object | yes | One fake string value for each placeholder. Use `{}` if there are none. |
| `tags` | array of strings | no | Labels, such as the edge cases below. |

No other fields are used.

## Placeholder rules

- Write placeholders as `{placeholder_name}`. The name must match `[A-Za-z][A-Za-z0-9_]*`.
- Do not use positional (`{}`, `{0}`), attribute (`{user.name}`), index (`{items[0]}`), conversion (`{name!r}`) or format (`{amount:.2f}`) forms. Pass values already formatted.
- Do not use literal `{` or `}` in the message.
- The keys of `sample_data` must be exactly the placeholders in `text`. A placeholder may appear more than once but has one key.
- Put `₹` directly before an amount placeholder: `₹{amount}`.
- Reuse existing names where they fit, for example `user_name`, `order_id`, `amount`, `balance`, `due_date`, `date`, `time`, `otp`, `minutes`, `count`, `account_last4`, `card_last4`, `merchant_name`, `delivery_date`, `tracking_id` and `transaction_id`.

## Categories

| Category | Use for |
| --- | --- |
| `orders` | Order progress, delivery, returns and cancellations |
| `payments` | Debits, credits, transfers, refunds, bills and balances |
| `otp` | One-time passwords, verification codes and OTP safety notices |
| `reminders` | Upcoming or missed dues, appointments, renewals, carts and events |
| `account` | Sign-up, sign-in, password and profile changes |

## Edge-case tags

Some templates are deliberately awkward to translate. Their tags start with `edge-case:`.

| Tag | Meaning |
| --- | --- |
| `edge-case:no-placeholders` | The message has no placeholders. |
| `edge-case:repeated-placeholder` | A placeholder appears more than once. |
| `edge-case:starts-with-placeholder` | The first character of `text` is part of a placeholder. |
| `edge-case:ends-with-placeholder` | The last character of `text` is part of a placeholder (no full stop after it). |
| `edge-case:many-placeholders` | Five or more different placeholders. |
| `edge-case:short` | A very short, OTP-style message. |
| `edge-case:plural` | Contains a plural count, `{count}`. |
| `edge-case:case-ending` | A placeholder is the target of a preposition (`to {recipient_name}`). Tamil attaches case endings to such words. |

The `case-ending` tag marks chosen test cases. It does not list every template where a preposition comes before a placeholder, such as `on {due_date}`.

## Example

```json
{
  "payment_received": {
    "text": "You have received ₹{amount} from {sender_name}. It is now in your account.",
    "category": "payments",
    "description": "Sent when another person transfers money to the user.",
    "sample_data": {"amount": "300.00", "sender_name": "Meena"},
    "tags": ["edge-case:case-ending"]
  }
}
```

## Adding a template

1. Choose a new, descriptive id, usually starting with the subject (`order_`, `payment_`, `otp_`, `reminder_`, `account_`).
2. Add the entry to `templates/en.json` next to others of its category.
3. Write a polite, plain message, preferably under 160 characters.
4. Add `sample_data` with obviously fake values. Never use real names of customers, phone numbers, email addresses, street addresses or other personal data.
5. Add any edge-case tags that apply.
6. Run `pytest` from the repository root. The tests currently expect exactly 50 templates, so update that number in `tests/test_templates.py` when you add one.

## Translations

Translations are not stored in `en.json`. Each language has its own separate file. That format is defined in a later issue, not here.
