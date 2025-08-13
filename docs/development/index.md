# Development (for POGs)

Overall development requirements for repositories:

- Branches must not start with a digit (see <https://docs.gitlab.com/user/project/repository/branches/branch_rules/>)
- No forks allowed, work only in the given repository (see <https://docs.gitlab.com/user/group/access_and_permissions/#prevent-project-forking-outside-group>)

Use gitlabform to manage the branch rules? <https://gitlabform.github.io/gitlabform/reference/protected_branches/>

## Building the documentation

### Cleaning up the documentation

When a branch is deleted or moved, its contents won't be deleted automatically
from the repository.
Use the following script to get this done (remove the `--dry-run` flag to
effect the change).

Clean up for a specific directory:

```shell
./scripts/cleanup_docs_on_eos.py --repo-path cms-analysis-metadata/TAU/Run2-2016preVFP-UL-NanoAODv9 --base-path ./ --dry-run
```

For all repositories that are in the `repositories.txt` file of the
[scripts repository](https://gitlab.cern.ch/cms-analysis-metadata/scripts)
(here cloned to `../scripts/`):

```shell
./scripts/cleanup_docs_on_eos.py --repo-file ../scripts/repositories.txt --base-path ./ --dry-run
```
