# Dashboard & Analytics

The Dashboard view provides an operational overview of platform health, volume metrics, and recipient engagement.

![Domail Dashboard Overview](../manuals/UserInterfaceDocumentation/Pictures/DashboardScreen.png)

---

## Key Metrics Cards

1. **Total Ingestion Volume**: Number of communications received across REST, SOAP, and SMTP within the selected timeframe (Today, 7 Days, 30 Days, Custom Range).
2. **Delivery Success Rate**: Percentage of messages successfully accepted by remote MTAs (`DELIVERY_OK` vs. `DELIVERY_BOUNCE`).
3. **Verified Human Opens**: Engagement rate showing messages confirmed opened by genuine recipients (filtering automated bot pre-scanners).
4. **Active Suppressions**: Count of addresses added to the suppression list during the period.

---

## Real-Time Volume & Engagement Charts

The dashboard renders hourly and daily time-series charts visualizing:
- **Dispatched vs. Delivered**: Identifies transient delivery delays or remote greylisting spikes.
- **Engagement Timeline**: Tracks open and click latency relative to delivery time.

![Track-Link Confirmed User Opens Chart](../manuals/UserInterfaceDocumentation/Pictures/DashboardTrackLinksDays.png)

---

## Action Bar & Maintenance Controls

Administrators can trigger manual analytics recalculation or refresh cached metrics for specific reporting periods.
