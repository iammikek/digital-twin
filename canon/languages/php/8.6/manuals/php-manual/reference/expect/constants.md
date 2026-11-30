<!-- Source: PHP Documentation, php/doc-en, reference/expect/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Predefined Constants

`EXP_GLOB` (`int`)  
Indicates that the pattern is a glob-style string pattern.

`EXP_EXACT` (`int`)  
Indicates that the pattern is an exact string.

`EXP_REGEXP` (`int`)  
Indicates that the pattern is a regexp-style string pattern.

`EXP_EOF` (`int`)  
Value, returned by `expect_expectl`, when EOF is reached.

`EXP_TIMEOUT` (`int`)  
Value, returned by `expect_expectl` upon timeout of seconds, specified in value of [expect.timeout](#ini.expect.timeout)

`EXP_FULLBUFFER` (`int`)  
Value, returned by `expect_expectl` if no pattern have been matched.
