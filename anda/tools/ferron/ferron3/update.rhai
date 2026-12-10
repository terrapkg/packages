let tags = gh_tags("ferronweb/ferron");
tags.reverse();
for tag in tags {
    if tag.starts_with("3.") {
        rpm.global("tag", tag);
        tag.replace("-", "~");
        rpm.version(tag);
        break;
    }
}
