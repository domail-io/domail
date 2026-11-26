/**
 * Example Domail Processing Script
 *
 * Demonstrates:
 * 1. Dynamic sender branding based on recipient domain
 * 2. Header and return-path configuration
 * 3. RFC 8058 one-click unsubscribe injection
 * 4. Tracking exclusion for security links
 */

var recipient = to();

// 1. Dynamic branding by locale / domain
if (recipient.endsWith(".de")) {
    from("kundenservice@example.de", "Kundenservice");
} else if (recipient.endsWith(".fr")) {
    from("service@example.fr", "Service Client");
} else {
    from("support@example.com", "Customer Support");
}

replyTo("no-reply@example.com");
returnPath("bounces@example.com");

// 2. Enable Tracking with exclusion for password reset URLs
trackPixel(true);
trackLink(true);
trackLinkExclude("https://auth.example.com/reset");

// 3. Inject RFC 8058 One-Click Unsubscribe
unsubscribe(true);
var unsubUrl = getUnsubscribeUrl();

if (unsubUrl) {
    var footer = 
        '<div style="margin-top: 30px; font-size: 11px; color: #888; border-top: 1px solid #ddd; padding-top: 10px;">' +
        '  <p>To stop receiving notifications, you can <a href="' + unsubUrl + '">unsubscribe here</a>.</p>' +
        '</div>';
    html(html() + footer);
}
