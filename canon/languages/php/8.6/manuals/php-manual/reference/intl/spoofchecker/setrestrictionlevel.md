<!-- Source: PHP Documentation, php/doc-en, reference/intl/spoofchecker/setrestrictionlevel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Spoofchecker::setRestrictionLevel

Set the restriction level

# Description

    void Spoofchecker::setRestrictionLevel(int $level)

Sets the restriction level of SpoofChecker::isSuspicious.

# Parameters

`level`  
The restriction level of SpoofChecker::isSuspicious. One of `Spoofchecker::ASCII`, `Spoofchecker::SINGLE_SCRIPT_RESTRICTIVE`, `Spoofchecker::HIGHLY_RESTRICTIVE`, `Spoofchecker::MODERATELY_RESTRICTIVE`, `Spoofchecker::MINIMALLY_RESTRICTIVE`, or `Spoofchecker::UNRESTRICTIVE`. Defaults to `Spoofchecker::HIGHLY_RESTRICTIVE`.

# Return Values
