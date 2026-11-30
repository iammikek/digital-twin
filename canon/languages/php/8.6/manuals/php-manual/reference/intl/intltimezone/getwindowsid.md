<!-- Source: PHP Documentation, php/doc-en, reference/intl/intltimezone/getwindowsid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlTimeZone::getWindowsID

intltz_get_windows_id

Translate a system timezone into a Windows timezone

# Description

(method):

    string IntlTimeZone::getWindowsID(string $timezoneId)

:

    string intltz_get_windows_id(string $timezoneId)

Translates a system timezone (e.g. "America/Los_Angeles") into a Windows timezone (e.g. "Pacific Standard Time").

> [!NOTE]
> This function requires ICU version ≥ 52.

# Parameters

`timezoneId`  

# Return Values

Returns the Windows timezone.

# See Also

IntlTimeZone::getIDForWindowsID
