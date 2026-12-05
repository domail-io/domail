# FreeMarker Templates

Domail uses **Apache FreeMarker** to render dynamic, responsive HTML and plaintext email bodies from structured data models.

---

## Template Storage & Management

Templates are stored in the Domail database and managed via:
- **Management REST API**: Programmatic upload and versioning.
- **`domail-cli`**: Command-line template synchronization (`domail template create`, `domail template update`).
- **Web UI**: Rich visual editor with syntax highlighting, parameter insertion, TrackLinks, and live preview.

![Domail Template Design Editor](../manuals/UserInterfaceDocumentation/Pictures/TrackLinkTemplate.png)

---

## Syntax & Core Constructs

### 1. Variable Interpolation
Display dynamic variables passed in `templateData`:
```html
<p>Hello, ${customerName}!</p>
```

#### Safe Null Handling
To avoid rendering failures if a variable is missing:
```html
<p>Welcome, ${customerName!"Valued Customer"}!</p>
```

### 2. Conditionals (`#if`, `#elseif`, `#else`)
Render content conditionally based on payload attributes:
```html
<#if isPremiumUser?? && isPremiumUser>
  <div class="badge">VIP Member Priority Support</div>
<#else>
  <div class="badge">Standard Support</div>
</#if>
```

### 3. Iteration (`#list`)
Loop over arrays or lists of objects (e.g. order line items):
```html
<table class="order-items">
  <thead>
    <tr>
      <th>Description</th>
      <th>Quantity</th>
      <th>Price</th>
    </tr>
  </thead>
  <tbody>
    <#list items as item>
      <tr>
        <td>${item.description}</td>
        <td>${item.quantity}</td>
        <td>\$${item.price}</td>
      </tr>
    </#list>
  </tbody>
</table>
```

### 4. Date & Currency Formatting
Format dates and numbers cleanly:
```html
<p>Order Date: ${orderDate?string["MMMM dd, yyyy"]}</p>
<p>Total: \$${totalAmount?string[",##0.00"]}</p>
```

---

## Best Practices for Email Templates

1. **Inline CSS Styles**: Most email clients ignore external `<link>` stylesheets. Use inline styles on table cells and text elements.
2. **Table-Based Layout**: Use nested HTML `<table>` elements with explicit widths rather than CSS grid or complex flexbox to ensure compatibility with desktop clients (such as Microsoft Outlook).
3. **Always Provide Fallbacks**: Use `!""` or `!defaultValue` for optional fields to prevent FreeMarker `InvalidReferenceException` rendering halts.
4. **Test Plaintext Generation**: Provide a matching plaintext template version to satisfy antispam scoring filters.
