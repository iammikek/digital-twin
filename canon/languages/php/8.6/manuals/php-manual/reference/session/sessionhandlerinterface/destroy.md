<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandlerinterface/destroy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandlerInterface::destroy

Destroy a session

# Description

    bool SessionHandlerInterface::destroy(string $id)

Destroys a session. Called by `session_regenerate_id` (with \$destroy = `true`), `session_destroy` and when `session_decode` fails.

# Parameters

`id`  
The session ID being destroyed.

# Return Values
