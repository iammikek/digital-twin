<!-- Source: PHP Documentation, php/doc-en, reference/intl/intltimezone/getidforwindowsid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlTimeZone::getIDForWindowsID

intltz_get_id_for_windows_id

Translate a Windows timezone into a system timezone

# Description

(method):

    string IntlTimeZone::getIDForWindowsID(string $timezoneId, [string $region = null])

:

    string intltz_get_id_for_windows_id(string $timezoneId, [string $region = null])

Translates a Windows timezone (e.g. "Pacific Standard Time") into a system timezone (e.g. "America/Los_Angeles").

> [!NOTE]
> This function requires ICU version ≥ 52.

# Parameters

`timezoneId`  

`region`  

# Return Values

Returns the system timezone.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `region` is now nullable. |

# See Also

IntlTimeZone::getWindowsID
