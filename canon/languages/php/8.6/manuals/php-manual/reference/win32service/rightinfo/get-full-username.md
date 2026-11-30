<!-- Source: PHP Documentation, php/doc-en, reference/win32service/rightinfo/get-full-username.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Win32Service\RightInfo::getFullUsername

Return the domain and username

# Description

    string Win32Service\RightInfo::getFullUsername()

Return the domain and username separated by anti-slash `\`.

# Parameters

# Return Values

Returns the domain and username. If the domain is `null`, returns only the username; returns `null` if no username is found.

# See Also

Win32Service\RightInfo::\_\_construct

Win32Service\RightInfo::getRights

Win32Service\RightInfo::isGrantAccess

Win32Service\RightInfo::isDenyAccess

Win32Service\RightInfo::getUsername
