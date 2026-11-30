<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/setsecurityprefs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::setSecurityPrefs

Set security preferences

# Description

    int XSLTProcessor::setSecurityPrefs(int $preferences)

Sets the security preferences.

# Parameters

`preferences`  
The new security preferences. The following constants can be ORed: `XSL_SECPREF_READ_FILE`, `XSL_SECPREF_WRITE_FILE`, `XSL_SECPREF_CREATE_DIRECTORY`, `XSL_SECPREF_READ_NETWORK`, `XSL_SECPREF_WRITE_NETWORK`. Alternatively, `XSL_SECPREF_NONE` or `XSL_SECPREF_DEFAULT` can be passed.

# Return Values

Returns the old security preferences.
