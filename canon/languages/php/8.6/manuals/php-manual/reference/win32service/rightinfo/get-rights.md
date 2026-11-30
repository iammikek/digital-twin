<!-- Source: PHP Documentation, php/doc-en, reference/win32service/rightinfo/get-rights.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Win32Service\RightInfo::getRights

Return the rights list

# Description

    array Win32Service\RightInfo::getRights()

Return the user's right list.

# Parameters

# Return Values

Return the user's right list.

The array index is the binary mask of right represented by the [constants rights](#win32service.constants.rights).

The value is a string with the Windows constant name (without `WIN32_` prefix).

# See Also

Win32Service\RightInfo::\_\_construct

Win32Service\RightInfo::isGrantAccess

Win32Service\RightInfo::isDenyAccess

Win32Service\RightInfo::getFullUsername

Win32Service\RightInfo::getUsername

Win32Service\RightInfo::getDomain

Win32 Rights constants
