<!-- Source: PHP Documentation, php/doc-en, reference/intl/spoofchecker/setchecks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Spoofchecker::setChecks

Set the checks to run

# Description

    void Spoofchecker::setChecks(int $checks)

Sets the checks that will be performed by SpoofChecker::isSuspicious.

# Parameters

`checks`  
The checks that will be performed by SpoofChecker::isSuspicious. A bitmask of `Spoofchecker::SINGLE_SCRIPT_CONFUSABLE`, `Spoofchecker::MIXED_SCRIPT_CONFUSABLE`, `Spoofchecker::WHOLE_SCRIPT_CONFUSABLE`, `Spoofchecker::ANY_CASE`, `Spoofchecker::SINGLE_SCRIPT`, `Spoofchecker::INVISIBLE`, or `Spoofchecker::CHAR_LIMIT`. Defaults to all checks as of ICU 58; prior to that version, `Spoofchecker::SINGLE_SCRIPT` was excluded.

# Return Values
