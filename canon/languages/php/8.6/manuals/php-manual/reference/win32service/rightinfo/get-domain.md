<!-- Source: PHP Documentation, php/doc-en, reference/win32service/rightinfo/get-domain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Win32Service\RightInfo::getDomain

Return the user's domain

# Description

    string Win32Service\RightInfo::getDomain()

Return the user's domain.

# Parameters

# Return Values

Return the domain name or `null` if no domain found (local account or user GUID resolve fail).

# See Also

Win32Service\RightInfo::\_\_construct

Win32Service\RightInfo::getRights

Win32Service\RightInfo::isGrantAccess

Win32Service\RightInfo::isDenyAccess

Win32Service\RightInfo::getFullUsername

Win32Service\RightInfo::getUsername
