from spack_repo.builtin.build_systems.python import PythonPackage
from spack.package import depends_on, license, version


class PySnaptol(PythonPackage):
    """Pytest plugin for snapshot testing with floating-point tolerances."""

    homepage = "https://github.com/PlasmaFAIR/snaptol"
    git = "https://github.com/PlasmaFAIR/snaptol.git"

    license("MIT")

    # Release version git tags
    tagged_versions = [
        "0.0.1",
        "0.0.2",
        "0.0.3",
        "0.0.4",
        "0.0.5",
        "0.1.0",
        "0.1.1",
    ]
    for v in tagged_versions:
        version(v, tag=f"v{v}")

    # Treat intermediate versions, mapped to specific Git commits, as release candidates ('rc' suffixes)
    #  - Can be used internally or by consuming packages when inter-release changes break something
    #  - By convention, commit hashes point to main; i.e. the commit where the breaking change was merged in
    #  - If the next release version isn't known - increment the last release version by 0.0.1
    # Format (don't change the line below, as it is used in CI to update package versions!)
    #   version("<next_release_version>rc<date_in_YYYYMMDD>", commit="<git_hash>")

    # Compatible Python versions
    depends_on("python@3.11:", type=("build", "run"))

    # Build dependencies
    depends_on("py-setuptools@77:", type="build")
    depends_on("py-setuptools-scm@6.2:+toml", type="build")
    depends_on("py-wheel", type="build")

    # Runtime dependencies
    depends_on("py-numpy@2.0.0:", type=("build", "run"))
    depends_on("py-pytest@8.4.1:", type=("build", "run"))
