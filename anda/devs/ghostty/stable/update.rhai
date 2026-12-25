let tags = gh_tags("ghostty-org/ghostty").filter(|t| t.starts_with("v") && !t.starts_with("vt-"));

if tags.len() > 0 {
  rpm.version(tags[-1]);
}
