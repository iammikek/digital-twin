<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-bodystruct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_bodystruct

Read the structure of a specified body section of a specific message

# Description

    stdClass imap_bodystruct(IMAP\Connection $imap, int $message_num, string $section)

Read the structure of a specified body section of a specific message.

# Parameters

`message_num`  
The message number

`section`  
The body section to read

# Return Values

Returns the information in an object, . For a detailed description of the object structure and properties see `imap_fetchstructure`.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_fetchstructure`
