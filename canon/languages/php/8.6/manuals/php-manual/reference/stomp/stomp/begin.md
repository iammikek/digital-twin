<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/begin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::begin

stomp_begin

Starts a transaction

# Description

(method):

    bool Stomp::begin(string $transaction_id, [array $headers])

:

    bool stomp_begin(resource $link, string $transaction_id, [array $headers])

Starts a transaction.

# Parameters

`transaction_id`  
The transaction id.

# Return Values

# Examples

See `stomp_commit` or `stomp_abort`.

# Notes
