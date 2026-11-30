<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandlerinterface/open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandlerInterface::open

Initialize session

# Description

    bool SessionHandlerInterface::open(string $path, string $name)

Re-initialize existing session, or creates a new one. Called when a session starts or when `session_start` is invoked.

# Parameters

`path`  
The path where to store/retrieve the session.

`name`  
The session name.

# Return Values

# See Also

`session_name`, The [session.auto-start](#ini.session.auto-start) configuration directive.
