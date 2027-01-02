# ITOps360 – Native Theme Architecture

[← Back to Project README](../README.md)

---

## Native Theme Architecture

ITOps360 supports native Streamlit Light and Dark themes through centralized appearance configuration and shared dashboard styling.

The current theme architecture uses Streamlit's native appearance settings as the primary mechanism for theme selection instead of maintaining a separate custom theme selector.

This architecture provides consistent appearance management across all four dashboard pages while supporting native Streamlit components, interactive charts, analytical data tables, and custom system health indicators.

### Theme Architecture Overview

```mermaid
flowchart TD

    USER["Dashboard User"]
    SETTINGS["Native Streamlit Settings"]
    ACTIVE["Active Streamlit Theme"]

    USER --> SETTINGS
    SETTINGS --> ACTIVE

    subgraph CONFIG["Centralized Theme Configuration"]
        TOML[".streamlit/config.toml"]
        LIGHT["Light Theme Configuration"]
        DARK["Dark Theme Configuration"]

        TOML --> LIGHT
        TOML --> DARK
    end

    LIGHT --> ACTIVE
    DARK --> ACTIVE

    subgraph SHARED["Shared Theme Utilities"]
        MODULE["dashboard/theme.py"]
        DETECT["Active Theme Detection"]
        STYLE["Shared Dashboard Styling"]
        CHART["Theme-Aware Chart Colors"]
        STATUS["Theme-Aware Health Status Colors"]

        MODULE --> DETECT
        DETECT --> STYLE
        DETECT --> CHART
        DETECT --> STATUS
    end

    ACTIVE --> DETECT
    ACTIVE --> NATIVE["Native Streamlit Components"]

    STYLE --> DASH["Interactive Dashboard"]
    CHART --> DASH
    STATUS --> DASH
    NATIVE --> DASH

    subgraph PAGES["Dashboard Pages"]
        OVERVIEW["System Overview"]
        PERFORMANCE["Performance Monitoring"]
        ALERTS["Alerts and Events"]
        REPORTS["SQL Reports and Analytics"]
    end

    DASH --> OVERVIEW
    DASH --> PERFORMANCE
    DASH --> ALERTS
    DASH --> REPORTS

    classDef interaction fill:#1E3A5F,stroke:#60A5FA,color:#FFFFFF
    classDef configuration fill:#374151,stroke:#9CA3AF,color:#FFFFFF
    classDef utilities fill:#78350F,stroke:#FBBF24,color:#FFFFFF
    classDef dashboard fill:#14532D,stroke:#4ADE80,color:#FFFFFF
    classDef pages fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF

    class USER,SETTINGS,ACTIVE interaction
    class TOML,LIGHT,DARK configuration
    class MODULE,DETECT,STYLE,CHART,STATUS utilities
    class NATIVE,DASH dashboard
    class OVERVIEW,PERFORMANCE,ALERTS,REPORTS pages
```

The diagram represents the logical relationships between native theme selection, centralized configuration, shared styling utilities, and dashboard presentation.

### Theme Architecture Components

| Component | Responsibility |
|---|---|
| Native Streamlit Settings | Allow users to select their preferred dashboard appearance. |
| Active Streamlit Theme | Provide the current native appearance context. |
| `.streamlit/config.toml` | Define centralized Light and Dark theme configuration. |
| `dashboard/theme.py` | Provide shared styling and theme-aware color utilities. |
| `st.context.theme` | Allow application code to determine the active native theme. |
| Native Streamlit Components | Apply native theme configuration to supported interface components. |
| Shared Dashboard Styling | Provide consistent layout, metric card styling, and visual presentation. |
| Performance Chart Colors | Provide theme-aware CPU, memory, and disk visualization colors. |
| Health Status Colors | Provide theme-aware Healthy, Warning, and Critical status indicators. |
| Dashboard Pages | Present monitoring and analytical functionality using the shared theme architecture. |

### Theme Architecture Design Principles

The native theme architecture follows several design principles.

#### Single Source of Truth

Streamlit's native theme selection serves as the primary source of truth for the active dashboard appearance.

The application does not maintain a separate custom theme selection state that can conflict with the native Streamlit appearance settings.

#### Centralized Configuration

Light and Dark theme properties are defined in the shared Streamlit configuration file:

```text
.streamlit/config.toml
```

Centralized configuration reduces the need to independently define appearance properties within individual dashboard pages.

#### Shared Styling Utilities

Reusable dashboard styling and theme-aware color functions are implemented in:

```text
dashboard/theme.py
```

The shared utility module reduces duplicated styling logic and supports consistent visual presentation across dashboard pages.

#### Separation of Concerns

Theme configuration and presentation logic are maintained separately from system monitoring, alert management, database operations, synthetic data generation, and SQL reporting.

Changing the dashboard appearance does not change the application's operating mode, database selection, monitoring records, or analytical calculations.

#### Native Component Compatibility

Native Streamlit theme configuration provides appearance settings for supported dashboard components, including application backgrounds, sidebar backgrounds, text, borders, data tables, and chart color palettes.

Shared application styling complements the native configuration where additional presentation customization is required.

### Dashboard Theme Coverage

| Dashboard Page | Light Theme | Dark Theme | Shared Styling |
|---|---|---|---|
| System Overview | Supported | Supported | Applied |
| Performance Monitoring | Supported | Supported | Applied |
| Alerts & Events | Supported | Supported | Applied |
| SQL Reports & Analytics | Supported | Supported | Applied |

The native theme architecture is shared across Local Mode and Demo Mode.

The same appearance configuration is available when running the dashboard locally or accessing the public Streamlit Community Cloud demonstration.

### Theme and Application Data Independence

Dashboard appearance is independent of the application's monitoring and analytical data.

| Application Component | Affected by Theme Selection |
|---|---|
| Dashboard Background | Yes |
| Sidebar Appearance | Yes |
| Text and Border Colors | Yes |
| Metric Card Appearance | Yes |
| Chart Color Presentation | Yes |
| Data Table Appearance | Yes |
| Health Status Indicator Colors | Yes |
| Application Operating Mode | No |
| Database Selection | No |
| Stored Monitoring Records | No |
| Stored Alert Records | No |
| SQL Reporting Calculations | No |
| Monitoring Scheduler Configuration | No |

Theme selection changes the visual presentation of available information without changing the underlying monitoring dataset.

The native theme architecture allows ITOps360 to provide a consistent interactive dashboard experience while maintaining separation between application presentation, configuration, and data processing.


### Streamlit Theme Configuration

ITOps360 defines its native appearance configuration in the following repository file:

```text
.streamlit/config.toml
```

The configuration file uses TOML syntax to define centralized Light and Dark theme properties, sidebar appearance, data table styling, and chart color palettes.

The configuration is shared across all four dashboard pages and is included in the GitHub repository to support consistent appearance configuration in local and cloud environments.

#### Theme Configuration Structure

The configuration contains four primary sections:

| Configuration Section | Responsibility |
|---|---|
| `[theme.light]` | Define the main Light Theme appearance and chart palettes. |
| `[theme.light.sidebar]` | Define Light Theme sidebar appearance. |
| `[theme.dark]` | Define the main Dark Theme appearance and chart palettes. |
| `[theme.dark.sidebar]` | Define Dark Theme sidebar appearance. |

The application does not define a fixed `theme.base` value, allowing users to select their preferred appearance through Streamlit's native theme settings.

#### Main Application Color Configuration

The following color properties define the primary appearance of the dashboard:

| Configuration Property | Light Theme | Dark Theme |
|---|---|---|
| `primaryColor` | `#0284C7` | `#38BDF8` |
| `backgroundColor` | `#F8FAFC` | `#0E1117` |
| `secondaryBackgroundColor` | `#FFFFFF` | `#1F2937` |
| `textColor` | `#1E293B` | `#F9FAFB` |
| `borderColor` | `#CBD5E1` | `#374151` |
| `dataframeHeaderBackgroundColor` | `#E2E8F0` | `#1F2937` |

These properties provide centralized appearance configuration for supported Streamlit interface components.

#### Sidebar Color Configuration

The sidebar uses dedicated theme configuration sections to maintain visual consistency while providing separation between dashboard navigation and analytical content.

| Configuration Property | Light Sidebar | Dark Sidebar |
|---|---|---|
| `primaryColor` | `#0284C7` | `#38BDF8` |
| `backgroundColor` | `#E2E8F0` | `#111827` |
| `secondaryBackgroundColor` | `#FFFFFF` | `#1F2937` |
| `textColor` | `#1E293B` | `#F9FAFB` |
| `borderColor` | `#CBD5E1` | `#374151` |
| `dataframeHeaderBackgroundColor` | `#CBD5E1` | `#374151` |

Sidebar configuration supports consistent presentation of application branding, navigation controls, application mode indicators, and dashboard refresh controls.

#### Theme Property Responsibilities

| Property | Responsibility |
|---|---|
| `primaryColor` | Define the primary accent color for supported interactive components. |
| `backgroundColor` | Define the primary application or sidebar background. |
| `secondaryBackgroundColor` | Define secondary interface surfaces. |
| `textColor` | Define the primary text color. |
| `borderColor` | Define supported interface border colors. |
| `dataframeHeaderBackgroundColor` | Define the background color of supported data table headers. |
| `chartCategoricalColors` | Define colors for categorical chart data and multiple data series. |
| `chartSequentialColors` | Define an ordered color palette for supported sequential visualizations. |

#### Categorical Chart Color Palettes

Each native theme defines six categorical chart colors.

| Color Position | Light Theme | Dark Theme |
|---|---|---|
| 1 | `#0284C7` | `#38BDF8` |
| 2 | `#7C3AED` | `#A78BFA` |
| 3 | `#059669` | `#34D399` |
| 4 | `#D97706` | `#FBBF24` |
| 5 | `#DC2626` | `#F87171` |
| 6 | `#0891B2` | `#22D3EE` |

Categorical palettes provide a centralized color configuration for supported chart components.

Individual dashboard visualizations may also use explicit theme-aware colors provided by the shared theme utility module.

#### Sequential Chart Color Palettes

Each native theme defines ten sequential chart colors.

| Color Position | Light Theme | Dark Theme |
|---|---|---|
| 1 | `#F0F9FF` | `#0C4A6E` |
| 2 | `#E0F2FE` | `#075985` |
| 3 | `#BAE6FD` | `#0369A1` |
| 4 | `#7DD3FC` | `#0284C7` |
| 5 | `#38BDF8` | `#0EA5E9` |
| 6 | `#0EA5E9` | `#38BDF8` |
| 7 | `#0284C7` | `#7DD3FC` |
| 8 | `#0369A1` | `#BAE6FD` |
| 9 | `#075985` | `#E0F2FE` |
| 10 | `#0C4A6E` | `#F0F9FF` |

The Light Theme sequential palette progresses from lighter blue shades to darker blue shades.

The Dark Theme sequential palette uses the reverse color order.

The ten-color configuration addresses the sequential palette length warning previously observed during application execution with Streamlit 1.69.0.

#### Complete Theme Configuration Reference

The following reference presents the theme properties used by the current application:

```toml
[theme.light]

primaryColor = "#0284C7"
backgroundColor = "#F8FAFC"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#1E293B"
borderColor = "#CBD5E1"
dataframeHeaderBackgroundColor = "#E2E8F0"

chartCategoricalColors = [
    "#0284C7",
    "#7C3AED",
    "#059669",
    "#D97706",
    "#DC2626",
    "#0891B2"
]

chartSequentialColors = [
    "#F0F9FF",
    "#E0F2FE",
    "#BAE6FD",
    "#7DD3FC",
    "#38BDF8",
    "#0EA5E9",
    "#0284C7",
    "#0369A1",
    "#075985",
    "#0C4A6E"
]

[theme.light.sidebar]

primaryColor = "#0284C7"
backgroundColor = "#E2E8F0"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#1E293B"
borderColor = "#CBD5E1"
dataframeHeaderBackgroundColor = "#CBD5E1"

[theme.dark]

primaryColor = "#38BDF8"
backgroundColor = "#0E1117"
secondaryBackgroundColor = "#1F2937"
textColor = "#F9FAFB"
borderColor = "#374151"
dataframeHeaderBackgroundColor = "#1F2937"

chartCategoricalColors = [
    "#38BDF8",
    "#A78BFA",
    "#34D399",
    "#FBBF24",
    "#F87171",
    "#22D3EE"
]

chartSequentialColors = [
    "#0C4A6E",
    "#075985",
    "#0369A1",
    "#0284C7",
    "#0EA5E9",
    "#38BDF8",
    "#7DD3FC",
    "#BAE6FD",
    "#E0F2FE",
    "#F0F9FF"
]

[theme.dark.sidebar]

primaryColor = "#38BDF8"
backgroundColor = "#111827"
secondaryBackgroundColor = "#1F2937"
textColor = "#F9FAFB"
borderColor = "#374151"
dataframeHeaderBackgroundColor = "#374151"
```

The repository configuration file remains the authoritative source for the application's current theme properties.

#### Configuration and Secrets Separation

The Streamlit theme configuration is maintained separately from environment-specific secrets.

| Configuration File | Responsibility | Git Tracking |
|---|---|---|
| `.streamlit/config.toml` | Shared application appearance and native theme configuration. | Tracked |
| `.streamlit/secrets.toml` | Optional local runtime secrets and environment-specific configuration. | Excluded |

The public Streamlit Community Cloud deployment receives its application mode configuration through the hosting platform's Secrets settings.

The shared theme configuration does not contain application credentials, private monitoring records, or confidential runtime secrets.

#### Theme Configuration Validation

The native theme configuration was previously evaluated during the dashboard refactoring process.

The validation included:

- Successful loading of the TOML configuration.
- Availability of all four theme configuration sections.
- Verification of main application and sidebar color properties.
- Verification of six categorical colors for each theme.
- Verification of ten sequential colors for each theme.
- Confirmation that no fixed `theme.base` value was configured.
- Manual Light and Dark Theme switching.
- Verification of chart and data table appearance.
- Verification of theme consistency across all four dashboard pages.
- Local and cloud application verification.

The configuration was evaluated using Streamlit 1.69.0.

Future Streamlit version upgrades may require additional compatibility testing.

#### Theme Configuration Maintenance

Developers should maintain shared appearance properties in `.streamlit/config.toml` rather than duplicating theme configuration across individual dashboard pages.

Changes to the shared configuration should be reviewed and validated in both Light and Dark themes.

Recommended validation areas include:

- Application and sidebar backgrounds.
- Text readability and visual contrast.
- Metric card appearance.
- Data table headers and cell presentation.
- Chart color consistency.
- Health status indicator readability.
- Theme switching and page navigation.
- Application runtime warnings and errors.

Theme configuration changes should be evaluated locally before publishing reviewed updates to the public deployment.

The centralized configuration supports maintainable dashboard appearance management while preserving Streamlit's native theme selection mechanism.


### Shared Theme Utility Module

ITOps360 implements reusable dashboard styling and theme-aware color utilities in the following module:

```text
dashboard/theme.py
```

The shared module complements the native Streamlit configuration defined in `.streamlit/config.toml`.

Its primary responsibility is to centralize presentation logic that would otherwise need to be duplicated across individual dashboard pages.

#### Shared Theme Functions

| Function | Responsibility |
|---|---|
| `get_active_theme()` | Determine the currently active native Streamlit theme. |
| `get_performance_chart_colors()` | Return theme-aware colors for CPU, memory, and disk visualizations. |
| `get_status_colors()` | Return theme-aware colors for system health indicators. |
| `apply_dashboard_theme()` | Apply reusable dashboard layout and component styling. |

These functions support consistent dashboard presentation without modifying monitoring data, database records, or application operating modes.

#### Active Theme Detection

The shared utility module uses Streamlit's native theme context:

```python
st.context.theme
```

The `get_active_theme()` function determines the current appearance by inspecting the native theme type.

The function returns one of the following application-level theme identifiers:

| Native Theme Type | Returned Identifier |
|---|---|
| Dark | `Dark` |
| Light | `Light` |

The implementation identifies the native dark theme explicitly and otherwise uses the Light theme identifier.

The active theme identifier is used by shared color utilities to select the appropriate presentation colors.

The application does not maintain a separate custom theme selection state through `st.session_state`.

#### Performance Chart Color Utilities

The `get_performance_chart_colors()` function provides a theme-aware color palette for resource utilization visualizations.

The function returns three colors in the following order:

1. CPU utilization.
2. Memory utilization.
3. Disk utilization.

| Resource | Light Theme | Dark Theme |
|---|---|---|
| CPU | `#0284C7` | `#38BDF8` |
| Memory | `#7C3AED` | `#A78BFA` |
| Disk | `#059669` | `#34D399` |

The resource color assignments remain consistent between appearance modes.

CPU utilization uses blue shades, memory utilization uses purple shades, and disk utilization uses green shades.

The specific color shades differ between Light and Dark themes to support readability against their respective backgrounds.

The shared performance color utility is used by the Performance Monitoring page to provide consistent resource visualization colors.

#### Health Status Color Utilities

The `get_status_colors()` function provides theme-aware colors for system health status presentation.

The application uses three primary health status categories:

| Health Status | Light Theme | Dark Theme |
|---|---|---|
| Healthy | `#15803D` | `#22C55E` |
| Warning | `#B45309` | `#FBBF24` |
| Critical | `#B91C1C` | `#F87171` |

The semantic color assignments remain consistent across both appearance modes:

- Green represents Healthy status.
- Amber or yellow represents Warning status.
- Red represents Critical status.

The shared color utility supports consistent health status presentation and alert-related visualizations.

Changing the active theme changes the presentation colors without changing the underlying health status classifications or alert records.

#### Shared Dashboard Styling

The `apply_dashboard_theme()` function applies reusable CSS styling to supported dashboard components.

The shared styling includes:

- Main dashboard content spacing.
- Dashboard subtitle presentation.
- Metric card backgrounds.
- Metric card borders.
- Metric card padding and rounded corners.
- Metric label and value presentation.
- Health status indicator colors.
- Divider appearance.

The shared styling complements Streamlit's native appearance configuration rather than replacing the native theme system.

#### Native Theme CSS Integration

The shared CSS uses native theme-aware styling properties where applicable.

Examples include:

```css
var(--secondary-background-color)
var(--border-color)
```

These properties allow shared interface styling to follow the active native theme.

The shared utility module also provides explicit theme-aware health status colors for application-specific visual indicators.

This approach combines native Streamlit component styling with reusable application-specific presentation rules.

#### Dashboard Page Integration

The shared utility module is integrated into all four dashboard pages.

| Dashboard File | Shared Styling | Additional Theme Utilities |
|---|---|---|
| `dashboard/app.py` | `apply_dashboard_theme()` | Shared dashboard and health indicator styling |
| `dashboard/pages/performance.py` | `apply_dashboard_theme()` | `get_performance_chart_colors()` |
| `dashboard/pages/alerts.py` | `apply_dashboard_theme()` | `get_status_colors()` |
| `dashboard/pages/reports.py` | `apply_dashboard_theme()` | `get_status_colors()` |

Each dashboard page retains responsibility for its own data retrieval, analytical calculations, charts, tables, and user interface components.

Shared presentation utilities reduce the need to maintain independent appearance logic in each page.

#### Native Configuration and Shared Styling Responsibilities

The native Streamlit configuration and shared utility module serve complementary responsibilities.

| Responsibility | Implementation |
|---|---|
| Native theme selection | Streamlit Settings |
| Main application appearance | `.streamlit/config.toml` |
| Sidebar appearance | `.streamlit/config.toml` |
| Native data table appearance | `.streamlit/config.toml` |
| Native categorical chart palettes | `.streamlit/config.toml` |
| Native sequential chart palettes | `.streamlit/config.toml` |
| Active theme detection | `dashboard/theme.py` |
| Shared dashboard layout styling | `dashboard/theme.py` |
| Resource-specific chart colors | `dashboard/theme.py` |
| Health status color utilities | `dashboard/theme.py` |

Streamlit's native theme system remains responsible for the active appearance.

The shared module reads the active appearance and provides additional application-specific styling.

#### Shared Utility Design Benefits

The centralized utility module provides several maintainability benefits:

- Reduced duplication of dashboard styling code.
- Consistent metric card presentation across dashboard pages.
- Centralized resource-specific chart colors.
- Centralized health status color definitions.
- Reduced risk of inconsistent page-specific appearance settings.
- Separation between presentation logic and analytical functionality.
- Simplified maintenance of shared dashboard styling.
- Consistent presentation across Local Mode and Demo Mode.

The shared utility architecture allows appearance-related improvements to be implemented centrally rather than requiring equivalent changes across multiple dashboard files.

#### Shared Styling Compatibility Considerations

Some application-specific CSS rules depend on Streamlit component structure and internal element selectors.

These selectors may change in future Streamlit releases.

The current shared styling implementation was previously evaluated using Streamlit 1.69.0.

Future Streamlit upgrades should include visual regression testing to verify that shared styling remains compatible with supported dashboard components.

Native Streamlit configuration should remain the preferred mechanism for appearance properties that are directly supported by the framework.

#### Shared Theme Utility Maintenance

When modifying the shared theme utility module, developers should verify:

- Active native theme detection.
- Light and Dark performance chart colors.
- Healthy, Warning, and Critical status colors.
- Metric card readability.
- Dashboard content spacing.
- Native data table appearance.
- Theme consistency across all four dashboard pages.
- Theme switching and navigation behavior.
- Local and cloud dashboard presentation.
- Application runtime warnings and errors.

Appearance-related changes should preserve the application's database isolation, monitoring functionality, SQL reporting calculations, and synthetic dataset behavior.

The shared theme utility module provides a maintainable presentation layer while preserving the separation between dashboard appearance and application functionality.


### Theme Selection and Dashboard Behavior

ITOps360 allows users to select their preferred dashboard appearance through Streamlit's native theme settings.

The native appearance selection mechanism is available in Local Mode, Demo Mode, and the public Streamlit Community Cloud deployment.

Users do not need to modify application source code or configuration files to change the dashboard appearance.

#### Change the Dashboard Theme

To switch between Light and Dark themes:

1. Open the ITOps360 dashboard.
2. Locate the Streamlit menu in the upper-right corner.
3. Open the menu using the three-dot control.
4. Select Settings.
5. Locate the Theme setting.
6. Select the preferred Light or Dark appearance.
7. Return to the dashboard and continue exploring the application.

The dashboard uses the selected native appearance together with the shared theme configuration and presentation utilities.

The exact appearance of the Streamlit settings interface may vary between framework versions.

#### Supported Appearance Modes

| Appearance Mode | Description |
|---|---|
| Light Theme | Uses light backgrounds, dark text, and theme-aware visualization colors. |
| Dark Theme | Uses dark backgrounds, light text, and theme-aware visualization colors. |

Both appearance modes provide access to the same dashboard functionality.

The selected appearance does not restrict access to monitoring reports, analytical visualizations, alert records, or dashboard controls.

#### Theme Availability by Execution Environment

| Execution Environment | Light Theme | Dark Theme | Selection Mechanism |
|---|---|---|---|
| Local Monitoring Mode | Supported | Supported | Native Streamlit Settings |
| Local Demo Mode | Supported | Supported | Native Streamlit Settings |
| Public Cloud Demo | Supported | Supported | Native Streamlit Settings |

The same shared theme configuration is used across the supported application execution environments.

The public dashboard does not require visitors to configure environment variables or modify TOML files to select their preferred appearance.

#### Theme Consistency Across Dashboard Pages

The native theme architecture supports consistent appearance across all four dashboard pages.

| Dashboard Page | Theme-Aware Components |
|---|---|
| System Overview | System health indicators, metric cards, historical charts, and monitoring summaries. |
| Performance Monitoring | Resource utilization metrics, performance charts, and historical data tables. |
| Alerts & Events | Alert metrics, status filters, alert frequency charts, and related system metrics. |
| SQL Reports & Analytics | Analytical summary metrics, SQL report tables, and report visualizations. |

Each page uses the active native theme and shared dashboard presentation utilities.

Users can navigate between dashboard pages without selecting their preferred theme separately for each page.

#### Theme Selection and Navigation Persistence

The selected native appearance remains consistent when navigating between dashboard pages within the same application session.

For example, users can select Light Theme and navigate through:

```text
System Overview
    -> Performance Monitoring
    -> Alerts & Events
    -> SQL Reports & Analytics
    -> System Overview
```

The dashboard pages continue using the selected native appearance during the navigation sequence.

The same navigation behavior applies when Dark Theme is selected.

The application relies on Streamlit's native theme management rather than maintaining a separate custom theme selection state.

Theme preference behavior across browser reloads, new browser sessions, different devices, and application restarts depends on Streamlit and browser behavior.

The application does not implement a separate persistent user preference database or cross-device theme synchronization mechanism.

#### Theme-Aware Dashboard Components

| Dashboard Component | Expected Appearance Behavior |
|---|---|
| Application Background | Follow the active native theme configuration. |
| Sidebar Background | Follow the corresponding native sidebar configuration. |
| Text and Labels | Use theme-aware text colors. |
| Metric Cards | Use shared styling and native theme-aware backgrounds and borders. |
| Native Charts | Use supported native chart palette configuration. |
| Performance Charts | Use shared theme-aware resource colors where explicitly configured. |
| Data Tables | Follow supported native Streamlit appearance properties. |
| Health Status Indicators | Use shared theme-aware status colors. |
| Interactive Controls | Follow supported native Streamlit component styling. |
| Dashboard Dividers | Use shared presentation styling. |

Native theme configuration and shared dashboard styling work together to provide consistent presentation.

#### Theme Selection and Dashboard Refresh

The Refresh Dashboard control is available through the dashboard sidebar.

The refresh operation clears cached dashboard data and reruns the application to retrieve available monitoring records and analytical results.

Theme selection and dashboard refresh serve different responsibilities.

| User Action | Primary Responsibility |
|---|---|
| Change Theme | Change the visual appearance of the dashboard. |
| Navigate Between Pages | Access different monitoring and analytical views. |
| Refresh Dashboard | Reload available monitoring data and analytical results. |
| Filter Alerts | Change the displayed subset of available alert records. |

Refreshing dashboard data does not intentionally change the selected native appearance.

Changing the dashboard theme does not initiate a monitoring collection cycle or generate additional synthetic monitoring records.

The dashboard refresh operation does not start the monitoring scheduler or change the configured application mode.

#### Theme Selection and Application Mode Independence

Application mode configuration and dashboard appearance configuration are independent.

The application operating mode determines the selected monitoring database and whether monitoring collection is enabled.

The native theme determines how the available information is presented.

| Application Property | Controlled by Application Mode | Controlled by Theme |
|---|---|---|
| Monitoring Data Source | Yes | No |
| Database Selection | Yes | No |
| Monitoring Scheduler Availability | Yes | No |
| Synthetic Dataset Initialization | Yes | No |
| Application Background | No | Yes |
| Sidebar Appearance | No | Yes |
| Chart Color Presentation | No | Yes |
| Metric Card Styling | No | Yes |
| Health Status Presentation Colors | No | Yes |

Switching between Light and Dark themes does not switch the application between Local Mode and Demo Mode.

The selected appearance does not change the configured database path or monitoring scheduler restrictions.

#### Synthetic Data Consistency During Theme Switching

The public Demo Mode dashboard uses a validated synthetic monitoring dataset.

The expected dataset configuration remains consistent across both appearance modes.

| Data Component | Light Theme | Dark Theme |
|---|---:|---:|
| Monitoring Records | 720 | 720 |
| Alert Records | 241 | 241 |
| Historical Monitoring Period | 30 days | 30 days |
| Monitoring Records per Day | 24 | 24 |
| Dashboard Pages | 4 | 4 |

Theme switching does not modify stored synthetic monitoring records, alert records, or SQL reporting calculations.

The appearance configuration changes presentation properties rather than the underlying dataset.

The displayed monitoring period may depend on when the synthetic database was initialized.

#### Theme Selection Troubleshooting

If the dashboard appearance does not match the selected native theme:

1. Open the native Streamlit Settings menu.
2. Confirm the selected Theme setting.
3. Navigate to another dashboard page and inspect its appearance.
4. Return to the original dashboard page.
5. Refresh the dashboard if cached data needs to be reloaded.
6. Reload the browser page if the interface remains inconsistent.
7. Confirm the selected theme again after reloading.

For local development, additional investigation may include reviewing:

- The installed Streamlit version.
- The shared `.streamlit/config.toml` configuration.
- The shared `dashboard/theme.py` utility module.
- Application runtime warnings and errors.
- Theme-aware chart and data table presentation.

Users should not delete monitoring databases, application logs, or runtime configuration files to resolve appearance-related issues.

#### Theme Behavior Summary

| Behavior | Current Implementation |
|---|---|
| Native Light Theme | Supported |
| Native Dark Theme | Supported |
| Theme Selection Through Streamlit Settings | Supported |
| Shared Appearance Configuration | Implemented |
| Shared Dashboard Styling | Implemented |
| Theme Consistency Across Four Pages | Previously verified |
| Theme-Aware Performance Chart Colors | Implemented |
| Theme-Aware Health Status Colors | Implemented |
| Theme Independence From Application Mode | Implemented |
| Theme Independence From Monitoring Data | Implemented |
| Separate Custom Theme Selector | Not used |
| Persistent User Preference Database | Not implemented |
| Cross-Device Theme Synchronization | Not implemented |

The native theme selection mechanism provides a consistent and configurable dashboard experience while preserving the independence of monitoring data, application configuration, and analytical functionality.


### Theme Refactoring and Verification Results

The ITOps360 dashboard underwent a native theme architecture refactoring to improve appearance consistency, reduce duplicated presentation logic, and align application-specific styling with Streamlit's native theme system.

The refactoring preserved the existing monitoring functionality, database architecture, SQL reporting capabilities, application operating modes, and four-page dashboard structure.

#### Previous Theme Architecture

The previous dashboard implementation used a custom sidebar appearance selector and application-managed theme state.

Individual dashboard pages contained separate styling configurations to support Light and Dark appearance modes.

Although this approach provided customizable dashboard backgrounds and presentation colors, the custom appearance state could become inconsistent with Streamlit's native component appearance.

The previous architecture also required similar styling logic to be maintained across multiple dashboard files.

#### Native Theme Refactoring Objectives

The refactoring was designed to achieve the following objectives:

- Use Streamlit's native theme selection as the primary appearance mechanism.
- Remove the separate custom sidebar theme selector.
- Eliminate the independent application-managed theme selection state.
- Centralize native Light and Dark theme configuration.
- Introduce reusable dashboard styling utilities.
- Reduce duplicated CSS across dashboard pages.
- Improve chart and data table appearance consistency.
- Preserve existing resource and health status color semantics.
- Maintain Local Mode and Demo Mode functionality.
- Preserve monitoring, database, and SQL reporting behavior.
- Validate appearance consistency in local and cloud environments.

#### Identified Appearance Issues

Two appearance-related issues were identified during dashboard verification and corrective development.

| Issue | Description | Resolution Status |
|---|---|---|
| UI-001 | Inconsistent appearance between custom theme settings and native Streamlit components. | Resolved within completed verification. |
| UI-002 | Sequential chart color palette length warnings during application execution. | Resolved within observed verification. |

#### UI-001: Theme Appearance Inconsistency

The previous custom theme implementation maintained an appearance selection mechanism independently of Streamlit's native theme settings.

This could result in inconsistent visual presentation between application backgrounds, charts, data tables, and other native interface components.

The issue was addressed through an architectural refactoring rather than additional independent page-specific appearance overrides.

Corrective changes included:

- Replacing the custom sidebar theme selector with native Streamlit theme settings.
- Introducing centralized theme configuration in `.streamlit/config.toml`.
- Introducing shared presentation utilities in `dashboard/theme.py`.
- Removing duplicated theme-related CSS from individual dashboard pages.
- Reading the active native theme through `st.context.theme`.
- Applying shared theme-aware resource and health status colors.
- Preserving native Streamlit component appearance behavior.

Subsequent local and cloud verification confirmed consistent Light and Dark appearance across all four dashboard pages within the tested scenarios.

#### UI-002: Sequential Color Palette Warning

During the initial native theme refactoring, the sequential chart color palettes contained five colors per appearance mode.

Runtime execution with Streamlit 1.69.0 produced sequential palette length warnings.

The corrective configuration expanded each sequential palette to ten colors.

| Configuration | Initial Refactoring | Corrected Configuration |
|---|---:|---:|
| Light Sequential Palette | 5 colors | 10 colors |
| Dark Sequential Palette | 5 colors | 10 colors |

The corrected Light Theme palette progresses from lighter blue shades to darker blue shades.

The corrected Dark Theme palette uses the reverse color order.

Configuration inspection confirmed ten sequential colors for each appearance mode.

Subsequent local runtime verification confirmed that the previously observed warning was no longer present during the tested theme switching scenarios.

The corrected configuration was subsequently published to GitHub and retrieved by the hosted application update mechanism.

Cloud verification did not identify a recurrence of the issue within the observed application behavior and available logs.

The available cloud update logs ended with the successful application update message and did not contain additional post-update runtime log entries.

Therefore, the cloud resolution assessment is limited to the observed evidence and completed manual verification rather than comprehensive post-update log coverage.

#### Refactoring File Changes

The native theme refactoring affected six repository files.

| File | Change Type | Responsibility |
|---|---|---|
| `.streamlit/config.toml` | Added | Centralized native theme configuration. |
| `dashboard/theme.py` | Added | Shared dashboard styling and theme-aware color utilities. |
| `dashboard/app.py` | Modified | Native theme integration and shared dashboard presentation. |
| `dashboard/pages/performance.py` | Modified | Shared styling and theme-aware resource chart colors. |
| `dashboard/pages/alerts.py` | Modified | Shared styling and theme-aware alert presentation. |
| `dashboard/pages/reports.py` | Modified | Shared styling and theme-aware report presentation. |

The refactoring preserved the existing monitoring modules, database management implementation, synthetic data generation logic, SQL reporting functions, and automated test suite.

#### Refactoring Change Statistics

The completed Git commit recorded the following changes:

| Change Statistic | Value |
|---|---:|
| Files Changed | 6 |
| New Files | 2 |
| Modified Files | 4 |
| Lines Added | 284 |
| Lines Removed | 312 |
| Net Line Change | -28 |

The reduction in total line count reflects the consolidation of previously duplicated presentation logic into centralized configuration and reusable utilities.

Line count alone is not a comprehensive measure of code quality or maintainability.

#### Local Theme Verification

The refactored dashboard was manually evaluated in the local development environment.

Verification included both Light and Dark themes across all four dashboard pages.

| Verification Area | Result |
|---|---:|
| System Overview - Light Theme | 14/14 PASS |
| System Overview - Dark Theme | 14/14 PASS |
| Performance Monitoring - Light Theme | 14/14 PASS |
| Performance Monitoring - Dark Theme | 14/14 PASS |
| Alerts & Events - Light Theme | 14/14 PASS |
| Alerts & Events - Dark Theme | 14/14 PASS |
| SQL Reports & Analytics - Light Theme | 16/16 PASS |
| SQL Reports & Analytics - Dark Theme | 16/16 PASS |
| Theme Switching and Navigation Persistence | 12/12 PASS |
| Final Local Theme Acceptance | 10/10 PASS |
| Total Local Manual Verification | 138/138 PASS |

The local verification evaluated dashboard readability, metric cards, chart presentation, data table appearance, health status colors, theme switching, navigation consistency, and expected synthetic data behavior.

#### Automated Regression Testing

The complete automated test suite was executed locally following the native theme refactoring.

The test command was:

```bash
ITOPS360_MODE=local python -m unittest discover -s tests -v
```

The recorded local regression test result was:

```text
Ran 48 tests in 0.444s

OK
```

The automated test suite covers the following application areas:

| Test Category | Tests |
|---|---:|
| Alert Management | 4 |
| Application Configuration | 5 |
| Database Management | 9 |
| Synthetic Demo Data | 11 |
| SQL Reporting | 10 |
| Monitoring Scheduler | 3 |
| Data Visualization | 6 |
| Total | 48 |

All 48 automated tests passed during the recorded local regression test execution.

These tests provide regression evidence for the covered application functionality.

Manual dashboard verification remains necessary because the automated unit test suite does not independently validate every interactive appearance behavior.

#### GitHub Integration

The reviewed native theme refactoring changes were committed to the GitHub repository.

| Release Component | Value |
|---|---|
| Commit | `5eb7259` |
| Commit Message | Refactor dashboard with native Streamlit theme support |
| Branch | `main` |
| Files Changed | 6 |
| GitHub Actions Run ID | `53091421020` |
| Continuous Integration Result | 48/48 PASS |

The associated GitHub Actions workflow completed successfully.

The recorded continuous integration test result was:

```text
Ran 48 tests in 0.606s

OK
```

Continuous integration evidence:

[Native Streamlit Theme Refactoring CI Run](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53091421020)

The continuous integration workflow and Streamlit Community Cloud application update mechanism operate independently.

#### Cloud Redeployment Verification

Following publication of the native theme refactoring changes, Streamlit Community Cloud retrieved the updated repository content.

The observed cloud update process included:

- Retrieving updated code from GitHub.
- Processing the application dependency configuration.
- Gracefully stopping the previous application server.
- Starting the updated application server.
- Reporting a successful application update.

The application continued using its existing public URL:

[ITOps360 Live Demo](https://itops360.streamlit.app/)

The available deployment logs confirmed that an application update occurred but did not explicitly display the deployed Git commit hash.

The deployment update was followed by manual verification of the hosted dashboard.

#### Cloud Theme Verification

The public dashboard was evaluated using both native appearance modes.

| Verification Area | Result |
|---|---:|
| System Overview - Light Theme | 14/14 PASS |
| System Overview - Dark Theme | 14/14 PASS |
| Performance Monitoring - Light Theme | 14/14 PASS |
| Performance Monitoring - Dark Theme | 14/14 PASS |
| Alerts & Events - Light Theme | 14/14 PASS |
| Alerts & Events - Dark Theme | 14/14 PASS |
| SQL Reports & Analytics - Light Theme | 16/16 PASS |
| SQL Reports & Analytics - Dark Theme | 16/16 PASS |
| Theme Switching and Navigation Persistence | 12/12 PASS |
| Final Cloud Theme Acceptance | 10/10 PASS |
| Total Cloud Manual Verification | 138/138 PASS |

The cloud verification confirmed the expected appearance behavior, dashboard navigation, chart and data table presentation, and synthetic dataset consistency within the completed manual verification scenarios.

#### Combined Manual Verification Results

| Verification Category | Local | Cloud | Combined |
|---|---:|---:|---:|
| Page-Level Theme Verification | 116/116 | 116/116 | 232/232 |
| Theme Switching and Navigation | 12/12 | 12/12 | 24/24 |
| Final Theme Acceptance | 10/10 | 10/10 | 20/20 |
| Total | 138/138 | 138/138 | 276/276 |

All recorded manual verification criteria passed.

The combined result represents manual verification criteria evaluated across two execution environments rather than 276 independent automated test cases.

#### Application Functionality Preservation

The native theme refactoring preserved the following application capabilities:

| Application Capability | Verification Result |
|---|---|
| Local Monitoring Mode | Preserved |
| Synthetic Demo Mode | Preserved |
| Local and Demo Database Isolation | Preserved |
| Automatic Demo Database Initialization | Preserved |
| Monitoring Scheduler Restrictions | Preserved |
| Four-Page Dashboard Navigation | Preserved |
| Cached Data Retrieval | Preserved |
| Manual Dashboard Refresh | Preserved |
| SQL Reporting Functionality | Preserved |
| Alert History and Filtering | Preserved |
| Synthetic Monitoring Records | 720 records |
| Synthetic Alert Records | 241 records |
| Automated Unit Test Suite | 48/48 PASS |
| Public Cloud Deployment | Previously verified |

The appearance refactoring did not require changes to the underlying monitoring dataset or SQL reporting architecture.

#### Refactoring Quality Assurance Summary

| Verification Type | Recorded Result |
|---|---:|
| Local Manual Theme Verification | 138/138 PASS |
| Cloud Manual Theme Verification | 138/138 PASS |
| Combined Manual Verification | 276/276 PASS |
| Local Automated Regression Tests | 48/48 PASS |
| GitHub Actions Continuous Integration | 48/48 PASS |

The automated test results represent separate executions of the same 48-test suite in local and continuous integration environments.

The manual verification results represent application behavior and appearance checks performed in the local and hosted dashboard environments.

These verification categories provide complementary evidence and should not be interpreted as a single count of unique automated test cases.

#### Verification Scope and Limitations

The recorded results describe the application version and verification scenarios evaluated during the native theme refactoring process.

The verification does not constitute:

- Comprehensive automated visual regression testing.
- Independent accessibility certification.
- Guaranteed compatibility with future Streamlit versions.
- Exhaustive testing across all browsers and devices.
- Comprehensive post-update cloud runtime log coverage.
- Production-scale performance or load testing.

Future application updates and dependency upgrades should be evaluated through appropriate regression testing and manual dashboard verification.

#### Native Theme Refactoring Outcome

The completed refactoring introduced a centralized native theme architecture, reduced duplicated presentation logic, and improved consistency between application-specific styling and native Streamlit components.

The shared theme architecture supports all four dashboard pages, both application operating modes, and the public Streamlit Community Cloud demonstration.

The recorded local regression tests, continuous integration results, and manual dashboard verification provide evidence that the refactored appearance architecture preserved the application's expected functionality within the tested scenarios.
